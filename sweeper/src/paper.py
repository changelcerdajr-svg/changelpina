"""Fase 3: escaner en vivo + simulador de PAPEL. No hay cuentas, llaves ni ordenes reales.

Cada corrida (pensada para ejecutarse cada hora):
  1. Liquida posiciones cuyos mercados ya cerraron.
  2. Revisa las ordenes limite virtuales abiertas. Hay dos modelos de llenado, y cada carpeta usa
     siempre el mismo (queda guardado en su state.json):
     - "historial" (meses 1 y 2): el punto medio bajo 1 tick de nuestro limite y la orden gano un
       sorteo (30%, o 50% en el agresivo). El punto medio no es una venta: infla los llenados.
     - "ventas" (mes 3 en adelante): ventas reales que cubren todas las acciones de la orden, al
       menos 1 tick por debajo del limite, mientras la orden seguia viva. Sin sorteo.
  3. Escanea mercados activos y coloca ordenes limite virtuales (maker) segun las reglas que
     pasaron el backtest sin sesgo (ver README), con los limites de riesgo del plan.
  4. Guarda el estado en data/paper/ y regenera data/paper/REPORT.md.

Solo lee APIs publicas de Polymarket (Gamma y CLOB).
"""
import json, os, sys, math, hashlib, csv, time, datetime as dt
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
from fetch_backtest import get, G
from api import mercados_ventana, ventas_desde
from categorias import clasifica, solo_ganador
from medicion import lectura, texto, ventaja, veredicto

MODELO = os.environ.get("MODELO", "historial")   # solo cuenta al crear una carpeta nueva: "historial" o "ventas"
INICIO = os.environ.get("INICIO", "")            # fecha ISO: una carpeta nueva no arranca antes
PROFILE = os.environ.get("PROFILE", "base")   # "base" (el del plan), "agresivo" u "optimo" (mes 2)

CAPITAL0 = 1000.0          # capital virtual
MAX_MARKET = 0.05          # 5% del capital por mercado
MAX_EVENT = 0.10           # 10% por evento (mercados del mismo partido/dia estan correlacionados)
MAX_CAT = 0.20             # 20% por categoria
STOP_LOSS = 0.15           # parar si la perdida acumulada llega a 15%
FILL_PROB = 0.30           # solo 30% de las ordenes limite se llenan
MIN_LIQ = 1000             # liquidez minima del mercado
MAX_DAYS = 45              # solo mercados que cierran en <= 45 dias
MAX_SPREAD = 0.03
ORDER_TTL_H = 12           # una orden virtual vive como maximo 12h
STUCK_DAYS = 7             # posicion "inmovilizada": mercado abierto > 7 dias despues de su fecha de fin
PAPER_WEEKS = 4
SCAN_AHEAD_H = 30          # hasta cuantas horas antes del fin se buscan mercados
BID_AT_ASK = False         # False: orden al punto medio. True: 1 tick por debajo del ask (primero en la fila)
DIR = "data/paper"

# Reglas: (nombre, categorias, horas hasta la fecha de fin [min, max], banda de precio [min, max))
# Vienen de data/universe_rules.csv: pasan en entrena y prueba, con seleccion adversa y en el peor caso.
RULES = [
    ("cripto_cierre", {"cripto"}, (0.0, 24.0), (0.97, 0.9995)),
    ("deportes_previo", {"deportes"}, (6.0, 30.0), (0.97, 0.9995)),
    ("otros_cierre", {"otros"}, (0.0, 24.0), (0.97, 0.9995)),
    ("post_fin_95_97", {"clima", "deportes", "otros", "cripto"}, (-12.0, -3.0), (0.95, 0.97)),
]

if PROFILE == "agresivo":
    # Mismo capital, el doble de tamano por jugada y por categoria, bandas mas anchas (desde 95c y,
    # con la fecha de fin ya pasada, desde 90c), ventanas mas largas (hasta 72h antes del fin), entra
    # tambien a clima, acepta mercados menos liquidos y puja mas alto para que le llenen mas seguido.
    # Varias de estas reglas NO pasaron todas las pruebas del backtest: es un experimento, no una mejora.
    MAX_MARKET, MAX_EVENT, MAX_CAT, STOP_LOSS = 0.10, 0.20, 0.40, 0.30
    FILL_PROB, MIN_LIQ, MAX_SPREAD, ORDER_TTL_H = 0.50, 500, 0.05, 24
    SCAN_AHEAD_H, BID_AT_ASK = 72, True
    DIR = "data/paper_agresivo"
    RULES = [
        ("cripto_cierre", {"cripto"}, (0.0, 72.0), (0.95, 0.9995)),
        ("deportes_previo", {"deportes"}, (1.0, 72.0), (0.95, 0.9995)),
        ("otros_cierre", {"otros"}, (0.0, 72.0), (0.95, 0.9995)),
        ("clima_cierre", {"clima"}, (6.0, 48.0), (0.95, 0.9995)),
        ("post_fin_90_97", {"clima", "deportes", "otros", "cripto"}, (-24.0, -3.0), (0.90, 0.97)),
    ]

if PROFILE == "optimo":
    # Disenado con el mes 1 (registro sombra de base y agresivo, ~43,000 oportunidades tocadas):
    # - Pujar al punto medio: las mismas oportunidades compradas casi al ask perdieron ~0.7 pts mas.
    # - Solo <=24h antes del fin: de 24 a 72h salio negativo en los dos perfiles.
    # - Solo 97c o mas: la banda 95-97c salio negativa en los dos.
    # - Sin la regla de "fecha de fin pasada": perdio en vivo en los dos perfiles.
    # - Deportes solo "quien gana/empate": spreads y over/under salieron negativos o en cero, y ahi
    #   estuvieron casi todas las perdidas del mes (Cruz Azul, Kuwait, Pendikspor, O/U...).
    # - Clima entra a prueba: en el backtest era de lo mejor y en vivo dio ~0 aun pujando casi al ask.
    # El tamano y los limites de riesgo son los del perfil base. Es una hipotesis para el mes 2, no algo probado.
    DIR = "data/paper_optimo"
    RULES = [
        ("cripto_cierre", {"cripto"}, (0.0, 24.0), (0.97, 0.9995)),
        ("otros_cierre", {"otros"}, (0.0, 24.0), (0.97, 0.9995)),
        ("deportes_ganador", {"deportes"}, (6.0, 24.0), (0.97, 0.9995), "solo_ganador"),
        ("clima_cierre", {"clima"}, (6.0, 24.0), (0.97, 0.9995)),
    ]

# Permite correr un perfil en otra carpeta (por ejemplo, un mes nuevo) sin tocar la del mes anterior.
DIR = os.environ.get("PAPER_DIR", DIR)

STATE = f"{DIR}/state.json"
LOG = f"{DIR}/log.jsonl"
REPORT = f"{DIR}/REPORT.md"
SHADOW_CSV = f"{DIR}/shadow_closed.csv"   # todas las oportunidades ya resueltas (sin limite de capital)
SHADOW_HDR = ["id", "rule", "cat", "px", "touched", "result", "ts", "end_ts", "closed_ts", "q"]
SHADOW_HDR_VENTAS = ["id", "condition_id", "token", "event_id", "rule", "cat", "px", "tick", "acciones", "estado", "vol_opt", "vol_cons",
                     "llena_opt", "llena_cons", "result", "placed_ts", "vence_ts", "end_ts", "closed_ts", "q"]
RECALCULO = "data/recalculo/resumen.json"
SCAN_BACK_H = max([12] + [-r[2][0] for r in RULES])   # el escaner mira tan atras como pida la regla mas larga
MAX_INTENTOS = 24          # corridas sin respuesta de la API antes de dejar una fila como "sin dato"

# Periodos en que el simulador corrio pero no podia ver ningun llenado.
SIN_DATOS = [("2026-12-10T19:02:00Z", "2026-12-15T15:58:00Z", "Polymarket retiro el historial de precios que usaba el simulador (HTTP 410)")]


FILTERS = {"solo_ganador": solo_ganador}


def now_utc():
    return dt.datetime.now(dt.timezone.utc)


def iso(t):
    return t.strftime('%Y-%m-%dT%H:%M:%SZ')


def parse_ts(s):
    if not s:
        return None
    try:
        s = s.replace(' ', 'T').replace('Z', '+00:00')
        if s.endswith('+00'):
            s += ':00'
        return dt.datetime.fromisoformat(s).timestamp()
    except Exception:
        return None


def load_state():
    if os.path.exists(STATE):
        return json.load(open(STATE, encoding="utf-8"))
    return dict(modelo=MODELO, capital0=CAPITAL0, cash=CAPITAL0, started=iso(now_utc()), orders=[], positions=[], closed=[],
                runs=[], halted=False, stats=dict(placed=0, filled=0, expired=0, touched_not_filled=0))


def log(ev, **kw):
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(json.dumps(dict(ts=iso(now_utc()), ev=ev, **kw), ensure_ascii=False) + "\n")


def quote(m):
    """Devuelve (lado, bid, ask, mid) del resultado favorito, a partir del libro del token 0."""
    bb, ba = m.get("bestBid"), m.get("bestAsk")
    if bb is None or ba is None or ba <= 0 or bb <= 0 or ba < bb:
        return None
    if (bb + ba) / 2 >= 0.5:
        side, bid, ask = 0, bb, ba
    else:
        side, bid, ask = 1, 1 - ba, 1 - bb
    return side, bid, ask, (bid + ask) / 2


def disputed(m):
    return "disput" in (m.get("umaResolutionStatuses") or "").lower() or "disput" in (m.get("umaResolutionStatus") or "").lower()


def match_rule(m, now):
    et = parse_ts(m.get("endDate"))
    qt = quote(m)
    if not et or not qt:
        return None
    if m.get("closed") or m.get("acceptingOrders") is False or disputed(m):
        return None
    if (m.get("liquidityNum") or 0) < MIN_LIQ:
        return None
    try:
        if len(json.loads(m["outcomes"])) != 2 or len(json.loads(m["clobTokenIds"])) != 2:
            return None
    except Exception:
        return None
    h = (et - now) / 3600
    if h > MAX_DAYS * 24:
        return None
    side, bid, ask, mid = qt
    if ask - bid > MAX_SPREAD:
        return None
    cat = clasifica(m)
    for name, cats, (h0, h1), (p0, p1), *extra in RULES:
        if extra and not FILTERS[extra[0]](m):
            continue
        if cat in cats and h0 < h <= h1 and p0 <= mid < p1:
            tick = float(m.get("orderPriceMinTickSize") or 0.001)
            px = math.floor((ask - tick if BID_AT_ASK else mid) / tick + 1e-9) * tick
            if px >= ask:
                px = ask - tick
            px = round(max(px, bid), 4)
            if not (p0 <= px < p1):
                return None
            return dict(rule=name, cat=cat, side=side, bid=round(bid, 4), ask=round(ask, 4), mid=round(mid, 4), px=px, tick=tick, hours=round(h, 2))
    return None


def scan(now):
    """(mercados, info). info cuenta ventanas que llegaron al tope, las que quedaron cortadas y los errores."""
    out, info = {}, dict(ventanas=0, topes=0, cortadas=0, errores=0)
    t0 = dt.datetime.fromtimestamp(int(now), dt.timezone.utc) - dt.timedelta(hours=SCAN_BACK_H)
    for k in range(0, int(SCAN_BACK_H + SCAN_AHEAD_H), 3):
        a = t0 + dt.timedelta(hours=k)
        info["ventanas"] += 1
        for m in mercados_ventana(a, a + dt.timedelta(hours=3), MIN_LIQ, info=info):
            out[m["id"]] = m
    return list(out.values()), info


def ids(m, side):
    """Identificadores para poder comprobar despues, contra las ventas reales, que habria pasado."""
    return dict(condition_id=m.get("conditionId") or "", token=json.loads(m["clobTokenIds"])[side],
                event_id=str(((m.get("events") or [{}])[0]).get("id") or ""), game_ts=parse_ts(m.get("gameStartTime")), placed_ts=time.time())


def vence(o):
    """Hasta cuando vive una orden: su plazo, 12h tras el fin del mercado o el inicio del partido, lo que
    llegue antes. Polymarket cancela las ordenes en espera de los mercados deportivos al empezar el juego."""
    v = min(o["placed_ts"] + ORDER_TTL_H * 3600, o["end_ts"] + 12 * 3600)
    return min(v, o["game_ts"]) if o["cat"] == "deportes" and (o.get("game_ts") or 0) > o["placed_ts"] else v


def lucky(oid):
    return int(hashlib.sha256(oid.encode()).hexdigest(), 16) % 100 < FILL_PROB * 100


def exposure(st):
    cat, ev = {}, {}
    for o in st["orders"] + st["positions"]:
        cat[o["cat"]] = cat.get(o["cat"], 0) + o["cost"]
        ev[o["event"]] = ev.get(o["event"], 0) + o["cost"]
    return cat, ev


def equity(st):
    return st["cash"] + sum(o["cost"] for o in st["orders"]) + sum(p["shares"] * p.get("mark", p["px"]) for p in st["positions"])


def settle(st, now):
    keep = []
    for p in st["positions"]:
        m = get(f"{G}/markets/{p['id']}")
        if not m:
            keep.append(p); continue
        try:
            pr = [float(x) for x in json.loads(m["outcomePrices"])]
        except Exception:
            pr = None
        if m.get("closed") and pr and len(pr) == 2:
            pay = p["shares"] * pr[p["side"]]
            st["cash"] += pay
            c = dict(p, payout=round(pay, 4), pnl=round(pay - p["cost"], 4), result=pr[p["side"]], closed_ts=iso(now_utc()),
                     days=round((now - p["fill_ts"]) / 86400, 2))
            st["closed"].append(c)
            log("settle", id=p["id"], q=p["q"], rule=p["rule"], px=p["px"], result=pr[p["side"]], pnl=c["pnl"], days=c["days"])
        else:
            qt = quote(m)
            if qt:
                side, bid, ask, mid = qt
                p["mark"] = round(mid if side == p["side"] else 1 - mid, 4)
            p["stuck"] = bool(now > p["end_ts"] + STUCK_DAYS * 86400)
            p["disputed"] = disputed(m)
            keep.append(p)
    st["positions"] = keep


H2 = "https://data-api.polymarket.com/v2/prices-history"   # la de CLOB se retiro el 10-dic-2026 (HTTP 410)
HIST = {"pedidos": 0, "fallos": 0}


def price_history(token, start, end, tries=3):
    """Precios minuto a minuto de un resultado entre start y end (segundos). Lista de {"t","p"}, o None si falla.
    Se ignoran los puntos con resolution_seconds 0: son el precio de liquidacion, no un precio al que se opero."""
    out, cursor = [], None
    while True:
        u = f"{H2}?token_id={token}&start={int(start)}&end={int(end)}&bucket_seconds=60&limit=10000"
        if cursor:
            u += f"&cursor={cursor}"
        r = get(u, tries=tries)
        HIST["pedidos"] += 1
        if not isinstance(r, dict) or not isinstance(r.get("data"), list):
            HIST["fallos"] += 1
            return None
        out += [{"t": x["timestamp"], "p": x["price"]} for x in r["data"] if x.get("resolution_seconds", 60) != 0]
        pg = r.get("pagination") or {}
        if not pg.get("has_more") or not pg.get("next_cursor"):
            return out
        cursor = pg["next_cursor"]


VENT = {"pedidos": 0, "fallos": 0}


def ventas_orden(o, hasta):
    """Lectura de ventas reales para una orden (o fila sombra) desde su colocacion. None si la API fallo."""
    VENT["pedidos"] += 1
    v = ventas_desde(o["condition_id"], o["placed_ts"]) if o.get("condition_id") else None
    if v is None:
        VENT["fallos"] += 1
        return None
    return lectura(v, o["token"], o["px"], o["tick"], o["shares"], o["placed_ts"], hasta)


def check_orders_ventas(st, now):
    """Modelo "ventas". La cartera compra con la lectura conservadora; la optimista solo se anota."""
    keep, s = [], st["stats"]
    for o in st["orders"]:
        fin = vence(o)
        r = ventas_orden(o, min(now, fin))
        if r is None:
            if now <= fin + MAX_INTENTOS * 3600:
                keep.append(o)          # no se sabe: se vuelve a preguntar, no se da por no llenada
                continue
            st["cash"] += o["cost"]; s["sin_dato"] = s.get("sin_dato", 0) + 1
            log("sin_dato", id=o["id"], rule=o["rule"], px=o["px"])
            continue
        o.update(vol_opt=round(r["vol_opt"], 2), vol_cons=round(r["vol_cons"], 2), t_opt=r["t_opt"])
        if r["t_cons"] is not None:
            st["positions"].append(dict(o, fill_ts=r["t_cons"], mark=o["px"]))
            s["filled"] += 1
            log("fill", id=o["id"], q=o["q"], rule=o["rule"], px=o["px"], cost=o["cost"], vol_opt=o["vol_opt"], vol_cons=o["vol_cons"])
        elif now > fin:
            st["cash"] += o["cost"]; s["expired"] += 1
            s["solo_optimista"] = s.get("solo_optimista", 0) + (r["t_opt"] is not None)
            log("expire", id=o["id"], rule=o["rule"], px=o["px"], vol_opt=o["vol_opt"], vol_cons=o["vol_cons"])
        else:
            keep.append(o)
    st["orders"] = keep


def check_orders(st, now):
    if st.get("modelo") == "ventas":
        return check_orders_ventas(st, now)
    keep = []
    for o in st["orders"]:
        h = price_history(o["token"], o["ts"], now)
        if h is None and now - o["ts"] <= ORDER_TTL_H * 3600 and now <= o["end_ts"] + 12 * 3600:
            keep.append(o)      # sin historial no se puede decidir; se reintenta en la siguiente corrida
            continue
        if h is None:
            st["cash"] += o["cost"]; st["stats"]["sin_dato"] = st["stats"].get("sin_dato", 0) + 1
            log("sin_dato", id=o["id"], rule=o["rule"], px=o["px"])
            continue
        pts = [x["p"] for x in h if x["t"] > o["ts"]]
        touched = any(p <= o["px"] - o["tick"] + 1e-9 for p in pts)
        if touched and lucky(o["oid"]):
            st["positions"].append(dict(o, fill_ts=now, mark=o["px"]))
            st["stats"]["filled"] += 1
            log("fill", id=o["id"], q=o["q"], rule=o["rule"], px=o["px"], cost=o["cost"])
            continue
        if touched:
            st["cash"] += o["cost"]; st["stats"]["touched_not_filled"] += 1
            log("touched_not_filled", id=o["id"], rule=o["rule"], px=o["px"])
            continue
        if now - o["ts"] > ORDER_TTL_H * 3600 or now > o["end_ts"] + 12 * 3600:
            st["cash"] += o["cost"]; st["stats"]["expired"] += 1
            log("expire", id=o["id"], rule=o["rule"], px=o["px"])
            continue
        keep.append(o)
    st["orders"] = keep


def place(st, now, markets):
    eq = equity(st)
    held = {o["id"] for o in st["orders"] + st["positions"]}
    recent = {c["id"] for c in st["closed"]}
    cands = []
    for m in markets:
        if m["id"] in held or m["id"] in recent:
            continue
        r = match_rule(m, now)
        if r:
            cands.append((m, r))
    cands.sort(key=lambda x: (abs(x[1]["hours"]), x[0]["id"]))
    n = 0
    for m, r in cands:
        cat, ev = exposure(st)
        event = str(((m.get("events") or [{}])[0]).get("id") or m["id"])
        budget = min(MAX_MARKET * eq, MAX_CAT * eq - cat.get(r["cat"], 0), MAX_EVENT * eq - ev.get(event, 0), st["cash"])
        if budget < 5:
            continue
        oid = f"{m['id']}-{int(now)}"
        o = dict(oid=oid, id=m["id"], q=m["question"], cat=r["cat"], rule=r["rule"], event=event, side=r["side"],
                 **ids(m, r["side"]), px=r["px"], tick=r["tick"], mid=r["mid"], bid=r["bid"], ask=r["ask"],
                 shares=round(budget / r["px"], 4), cost=round(budget, 4), ts=now, end_ts=parse_ts(m["endDate"]), hours=r["hours"],
                 liq=round(m.get("liquidityNum") or 0))
        st["cash"] -= o["cost"]
        st["orders"].append(o)
        st["stats"]["placed"] += 1
        n += 1
        log("order", id=o["id"], q=o["q"], rule=o["rule"], cat=o["cat"], px=o["px"], bid=o["bid"], ask=o["ask"], cost=o["cost"], hours=o["hours"])
    return len(cands), n


def shadow_rows():
    if not os.path.exists(SHADOW_CSV):
        return []
    with open(SHADOW_CSV, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def shadow_add(st, now, markets):
    """Registro sombra: cada oportunidad que detecta el escaner, una vez por mercado, sin limite de
    capital. Sirve para medir el edge con muestra grande; no mueve el capital virtual."""
    seen = {r["id"] for r in shadow_rows()} | {x["id"] for x in st["shadow"]}
    n = 0
    for m in markets:
        if m["id"] in seen:
            continue
        r = match_rule(m, now)
        if not r:
            continue
        st["shadow"].append(dict(id=m["id"], rule=r["rule"], cat=r["cat"], side=r["side"], **ids(m, r["side"]),
                                 shares=round(MAX_MARKET * CAPITAL0 / r["px"], 4), px=r["px"], tick=r["tick"], ts=int(now), end_ts=int(parse_ts(m["endDate"])), q=m["question"][:90], touched=None))
        n += 1
    return n


def shadow_medir_ventas(st, now):
    """Cuando la orden ya no viviria, medir contra ventas reales. Si la API no responde queda "sin_dato"."""
    due = [x for x in st["shadow"] if x["touched"] is None and now > vence(x)]
    with ThreadPoolExecutor(12) as ex:
        for x, r in zip(due, ex.map(lambda x: ventas_orden(x, vence(x)), due)):
            if r is None:
                x["fallos"] = x.get("fallos", 0) + 1
                if x["fallos"] >= MAX_INTENTOS:
                    x["touched"] = "sin_dato"
                continue
            x.update(touched="ok", vol_opt=round(r["vol_opt"], 2), vol_cons=round(r["vol_cons"], 2),
                     llena_opt=int(r["t_opt"] is not None), llena_cons=int(r["t_cons"] is not None))


def fila_ventas(x, result, closed_ts):
    d = dict(x, acciones=x["shares"], estado=x["touched"], result=result, closed_ts=int(closed_ts), vence_ts=int(vence(x)), placed_ts=round(x["placed_ts"], 1))
    return [d.get(k, "") for k in SHADOW_HDR_VENTAS]


def shadow_medir_historial(st, now):
    # cuando la orden habria expirado, ver si el punto medio llego a tocarla
    due = [x for x in st["shadow"] if x["touched"] is None and now - x["ts"] >= ORDER_TTL_H * 3600]

    def touch(x):
        h = price_history(x["token"], x["ts"], x["ts"] + ORDER_TTL_H * 3600, tries=2)
        if h is None:
            return x, None
        pts = [p["p"] for p in h if p["t"] > x["ts"]]
        return x, int(any(p <= x["px"] - x["tick"] + 1e-9 for p in pts))

    with ThreadPoolExecutor(12) as ex:
        for x, t in ex.map(touch, due):
            if t is None:
                x["fallos"] = x.get("fallos", 0) + 1
                if x["fallos"] >= MAX_INTENTOS:
                    x["touched"] = "sin_dato"      # nunca "no tocada": no se sabe
                continue
            x["touched"] = t


def shadow_update(st, now):
    nuevo = st.get("modelo") == "ventas"
    (shadow_medir_ventas if nuevo else shadow_medir_historial)(st, now)
    ready = [x for x in st["shadow"] if x["touched"] is not None and now > x["end_ts"] - 3600]
    closed = {}
    for i in range(0, len(ready), 50):
        ms = get(f"{G}/markets?limit=100&closed=true&" + "&".join(f"id={x['id']}" for x in ready[i:i + 50]), tries=2) or []
        for m in ms:
            try:
                pr = [float(v) for v in json.loads(m["outcomePrices"])]
                if len(pr) == 2:
                    closed[m["id"]] = (pr, parse_ts(m.get("closedTime")) or now)
            except Exception:
                pass
    if closed:
        primera = not os.path.exists(SHADOW_CSV)
        with open(SHADOW_CSV, "a", newline="", encoding="utf-8") as f:
            w = csv.writer(f)
            if primera:
                w.writerow(SHADOW_HDR_VENTAS if nuevo else SHADOW_HDR)
            for x in st["shadow"]:
                if x["id"] in closed:
                    pr, ct = closed[x["id"]]
                    w.writerow(fila_ventas(x, pr[x["side"]], ct) if nuevo else
                               [x["id"], x["rule"], x["cat"], x["px"], x["touched"], pr[x["side"]], x["ts"], x["end_ts"], int(ct), x["q"]])
        st["shadow"] = [x for x in st["shadow"] if x["id"] not in closed]
    return len(closed)


def shadow_report(st, L, now):
    """Escribe la seccion y devuelve (optimista, conservadora) medidas con ventas reales; (None, None) en el modelo viejo."""
    rows = shadow_rows()
    nuevo = st.get("modelo") == "ventas"
    L.append("\n## Registro sombra: todas las oportunidades detectadas, sin limite de capital\n")
    stuck = [x for x in st["shadow"] if now > x["end_ts"] + STUCK_DAYS * 86400]
    sin = sum(r.get("estado" if nuevo else "touched") == "sin_dato" for r in rows)
    L.append(f"- Resueltas: {len(rows)} | sin dato: {sin} | abiertas: {len(st['shadow'])} | abiertas mas de {STUCK_DAYS} dias despues de su fecha de fin: {len(stuck)}")
    if nuevo:
        L.append(f"- Orden de ${MAX_MARKET*CAPITAL0:.0f} por mercado, medida con ventas reales. \"Optimista\": se vendieron todas sus acciones al limite o mejor. "
                 "\"Conservadora\": se vendieron al menos 1 tick por debajo del limite.")
        modos = (("todas", lambda r: True), ("optimista", lambda r: r["llena_opt"] == "1"), ("conservadora", lambda r: r["llena_cons"] == "1"))
    else:
        L.append("- \"Tocadas\" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.")
        modos = (("todas", lambda r: True), ("tocadas", lambda r: r["touched"] == "1"))
    L.append("- El IC95 agrupa los mercados del mismo evento" + ("." if nuevo else " (aqui, por categoria y hora de cierre: estas filas no guardaron el evento)."))
    if not rows:
        return None, None
    L.append("\n| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |")
    L.append("|---|---|---|---|---|---|---|---|---|")
    tot = {}
    for g in sorted({r["rule"] for r in rows}) + ["TOTAL"]:
        for label, f in modos:
            v = ventaja([r for r in rows if (g == "TOTAL" or r["rule"] == g) and f(r)])
            if g == "TOTAL":
                tot[label] = v
            if v:
                ic = "-" if v["lo"] is None else f"{v['lo']:+.2f} a {v['hi']:+.2f}"
                L.append(f"| {g} | {label} | {v['n']} | {v['eventos']} | {v['precio']:.2f}c | {v['precio']+v['edge']:.2f}% | {v['edge']:+.2f} pts | {ic} | {v['perdidas']} |")
    bad = sorted([r for r in rows if float(r["result"]) < 1], key=lambda r: float(r["result"]) - float(r["px"]))[:10]
    if bad:
        L.append("\nPeores casos del registro sombra:\n")
        for r in bad:
            L.append(f"- {float(r['px'])*100:.1f}c -> pago {r['result']} | {r['rule']} | {r['q']}")
    return tot.get("optimista"), tot.get("conservadora")


def dias_efectivos(st, now):
    """Dias del periodo en que el simulador de verdad podia observar: cada corrida cubre hasta la siguiente,
    con tope de 2h, y no cuentan los periodos sin datos ni las corridas en que fallo la API."""
    ini = parse_ts(st["started"]); fin = min(now, ini + PAPER_WEEKS * 7 * 86400)
    ts = [(parse_ts(r["ts"]), r.get("datos", True)) for r in st["runs"]]
    huecos = [(parse_ts(a), parse_ts(b)) for a, b, _ in SIN_DATOS]
    total = 0
    for (a, ok), (sig, _) in zip(ts, ts[1:] + [(now, True)]):
        b = min(sig, a + 7200, fin); a = max(a, ini)
        if ok and b > a:
            total += (b - a) - sum(max(0, min(b, y) - max(a, x)) for x, y in huecos)
    return total / 86400


def recalculo_de(carpeta):
    try:
        return json.load(open(RECALCULO, encoding="utf-8"))["perfiles"].get(carpeta)
    except Exception:
        return None


def wilson(k, n, z=1.96):
    if n == 0:
        return (0, 0)
    ph = k / n; d = 1 + z * z / n
    c = (ph + z * z / (2 * n)) / d
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / d
    return (c - h, c + h)


def texto_veredicto(st, days, opt, cons):
    """Decide con el registro sombra medido con ventas reales. La cartera es una muestra chica: no decide."""
    if st.get("modelo") != "ventas":
        r = recalculo_de(DIR)
        if not r:
            return ["No concluyente: este mes se simulo con el punto medio, no con ventas reales, y no hay recalculo."]
        return [f"**{r['veredicto']}**, segun el recalculo con ventas reales del {r['fecha']} (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.",
                f"\n- Optimista: {texto(r['optimista'])}", f"- Conservadora: {texto(r['conservadora'])}"]
    falta = f"El periodo sigue abierto ({days:.1f} de {PAPER_WEEKS*7} dias). Hasta ahora: " if days < PAPER_WEEKS * 7 else ""
    return [f"{falta}**{veredicto(opt, cons)}**. \"Positivo\" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.",
            f"\n- Optimista: {texto(opt)}", f"- Conservadora: {texto(cons)}"]


def report(st):
    eq = equity(st); cap = st["capital0"]
    cl = st["closed"]; n = len(cl)
    started = dt.datetime.fromisoformat(st["started"].replace("Z", "+00:00"))
    days = (now_utc() - started).total_seconds() / 86400
    L = []
    L.append(f"# Sweeper de Polymarket: reporte del simulador de papel (perfil {PROFILE})\n")
    L.append("Dinero virtual. Ninguna orden real. Se regenera en cada corrida.\n")
    L.append(f"- Inicio: {st['started']} | dias corridos: {days:.1f} de {PAPER_WEEKS*7} | corridas: {len(st['runs'])}")
    L.append(f"- Dias efectivos (con datos para ver llenados): {dias_efectivos(st, now_utc().timestamp()):.1f} de {min(days, PAPER_WEEKS*7):.1f}")
    for a, b, motivo in SIN_DATOS:
        if parse_ts(a) < parse_ts(st["started"]) + PAPER_WEEKS * 7 * 86400 and parse_ts(b) > parse_ts(st["started"]):
            L.append(f"  - Sin datos del {a[:16].replace('T', ' ')} al {b[:16].replace('T', ' ')} UTC: {motivo}.")
    if st.get("categorias_v2"):
        L.append(f"- Categorias corregidas y escaner completo desde: {st['categorias_v2']}")
    esc = [r["scan"] for r in st["runs"] if r.get("scan")]
    if esc:
        L.append(f"- Escaner: {sum(e['topes'] for e in esc)} ventanas llegaron al tope de Gamma, {sum(e['cortadas'] for e in esc)} quedaron cortadas y {sum(e['errores'] for e in esc)} pedidos fallaron, en {len(esc)} corridas")
    L.append(f"- Capital inicial: ${cap:,.2f} | valor actual: ${eq:,.2f} | P&L: ${eq-cap:+,.2f} ({(eq/cap-1)*100:+.2f}%)")
    locked = sum(p["cost"] for p in st["positions"]); stuck = [p for p in st["positions"] if p.get("stuck")]
    L.append(f"- Efectivo libre: ${st['cash']:,.2f} | en ordenes abiertas: ${sum(o['cost'] for o in st['orders']):,.2f} ({len(st['orders'])}) | en posiciones: ${locked:,.2f} ({len(st['positions'])})")
    L.append(f"- Capital inmovilizado (mercado abierto > {STUCK_DAYS} dias tras su fecha de fin): ${sum(p['cost'] for p in stuck):,.2f} en {len(stuck)} posiciones")
    s = st["stats"]
    medio = (f"{s.get('solo_optimista', 0)} que solo se habrian llenado en la lectura optimista" if st.get("modelo") == "ventas"
             else f"{s['touched_not_filled']} tocadas sin llenarse (sorteo {FILL_PROB*100:.0f}%)")
    L.append(f"- Ordenes virtuales: {s['placed']} colocadas, {s['filled']} llenadas, {medio}, {s['expired']} expiradas, {s.get('sin_dato', 0)} sin dato")
    if st["halted"]:
        L.append(f"\n**SIMULACION DETENIDA: la perdida acumulada llego al {STOP_LOSS*100:.0f}%.**")
    L.append("\n## Operaciones cerradas: pago real contra precio pagado\n")
    if n:
        L.append("| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |")
        L.append("|---|---|---|---|---|---|---|---|")
        groups = sorted({c["rule"] for c in cl}) + ["TOTAL"]
        for g in groups:
            ss = [c for c in cl if g == "TOTAL" or c["rule"] == g]
            k = len(ss); w = sum(c["cost"] for c in ss)
            avgp = sum(c["px"] * c["cost"] for c in ss) / w
            pay = sum(c["result"] * c["cost"] for c in ss) / w
            lo, hi = wilson(sum(c["result"] for c in ss), k)
            L.append(f"| {g} | {k} | {avgp*100:.2f}c | {pay*100:.2f}% | {lo*100:.1f}-{hi*100:.1f}% | {(pay-avgp)*100:+.2f} pts | ${sum(c['pnl'] for c in ss):+,.2f} | {sum(c['days'] for c in ss)/k:.2f} |")
        worst = sorted(cl, key=lambda c: c["pnl"])[:10]
        L.append("\n## Peores casos\n")
        L.append("| P&L | Precio | Pago | Regla | Mercado |")
        L.append("|---|---|---|---|---|")
        for c in worst:
            if c["pnl"] < 0:
                L.append(f"| ${c['pnl']:+.2f} | {c['px']*100:.1f}c | {c['result']} | {c['rule']} | {c['q'][:90]} |")
    else:
        L.append("Todavia no hay operaciones cerradas.")
    if st["positions"]:
        L.append("\n## Posiciones abiertas\n")
        L.append("| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |")
        L.append("|---|---|---|---|---|---|")
        for p in sorted(st["positions"], key=lambda p: p["end_ts"])[:40]:
            L.append(f"| ${p['cost']:.2f} | {p['px']*100:.1f}c | {p.get('mark', p['px'])*100:.1f}c | {p['rule']} | {'si' if p.get('stuck') else ''} | {p['q'][:80]} |")
    opt, cons = shadow_report(st, L, now_utc().timestamp())
    L.append("\n## Veredicto\n")
    L += texto_veredicto(st, days, opt, cons)
    with open(REPORT, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")


def main():
    if INICIO and not os.path.exists(STATE) and now_utc().timestamp() < parse_ts(INICIO):
        print(f"{PROFILE} {DIR}: arranca el {INICIO}")
        return
    os.makedirs(DIR, exist_ok=True)
    st = load_state()
    st.setdefault("modelo", "historial")
    st.setdefault("shadow", [])
    now = now_utc().timestamp()
    nsh = shadow_update(st, now)
    settle(st, now)
    check_orders(st, now)
    eq = equity(st)
    if eq <= st["capital0"] * (1 - STOP_LOSS) and not st["halted"]:
        st["halted"] = True
        for o in st["orders"]:
            st["cash"] += o["cost"]
        st["orders"] = []
        log("halt", equity=round(eq, 2))
    started = dt.datetime.fromisoformat(st["started"].replace("Z", "+00:00")).timestamp()
    finished = now - started > PAPER_WEEKS * 7 * 86400
    nc = npl = nm = 0
    info = None
    if not st["halted"] and not finished:
        markets, info = scan(now)
        st.setdefault("categorias_v2", iso(now_utc()))
        if info["cortadas"] or info["errores"]:
            log("escaner", **info)
        nm = len(markets)
        nc, npl = place(st, now, markets)
        shadow_add(st, now, markets)
    st["cash"] = round(st["cash"], 4)
    ped, fal = HIST["pedidos"] + VENT["pedidos"], HIST["fallos"] + VENT["fallos"]
    st["runs"].append(dict(datos=not (ped and fal > ped / 2), scan=info, ts=iso(now_utc()), equity=round(equity(st), 2), cash=round(st["cash"], 2), orders=len(st["orders"]),
                           positions=len(st["positions"]), closed=len(st["closed"]), scanned=nm, candidates=nc, placed=npl,
                           shadow_open=len(st["shadow"]), shadow_closed=nsh))
    json.dump(st, open(STATE, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    report(st)
    r = st["runs"][-1]
    print(f"{PROFILE} corrida {len(st['runs'])}: escaneados {nm}, candidatos {nc}, ordenes nuevas {npl} | abiertas {r['orders']}, posiciones {r['positions']}, cerradas {r['closed']} | sombra abiertas {r['shadow_open']} | valor ${r['equity']}"
          + (f" | AVISO: fallaron los datos de precios o ventas en {fal} de {ped} pedidos" if ped and fal > ped / 2 else "")
          + (f" | AVISO: escaner incompleto, {info['cortadas']} ventanas cortadas" if info and info["cortadas"] else "")
          + (" | DETENIDA por perdida" if st["halted"] else "") + (" | periodo de papel terminado" if finished else ""))


if __name__ == "__main__":
    main()
