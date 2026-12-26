"""Recalcula los meses ya simulados con ventas reales. No toca data/paper ni data/mes2: solo los lee y
escribe en data/recalculo/ (una fila por oportunidad y un resumen.json que usan los reportes y el panel).

    python3 src/recalculo.py            # reanudable: las ventas bajadas quedan en data/ventas_cache.db

La orden de cada fila es la que habria puesto el perfil base u optimo: $50 al precio limite anotado.
La hora real de colocacion no se guardaba, asi que se usa el final de esa corrida (nunca antes de la real).
"""
import bisect, csv, datetime as dt, json, os, sqlite3, sys
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from api import GAMMA, pide, ventas_desde
from categorias import clasifica, solo_ganador
from medicion import lectura, texto, ventaja, veredicto

OUT, CACHE = "data/recalculo", "data/ventas_cache.db"
CARPETAS = ["data/paper", "data/mes2/base", "data/mes2/optimo"]
VIDA, DOLARES = 12 * 3600, 50.0
CAMPOS = ["id", "condition_id", "token", "event_id", "rule", "cat", "cat_nueva", "px", "tick", "acciones", "estado", "vol_opt", "vol_cons", "llena_opt",
          "llena_cons", "vol_opt_12h", "llena_opt_12h", "llena_cons_12h", "punto_medio", "result", "ts", "placed_ts", "vence_ts", "end_ts", "q"]


def seg(s):
    if not s:
        return None
    s = s.replace(" ", "T").replace("Z", "+00:00")
    return dt.datetime.fromisoformat(s + (":00" if s[-3] == "+" else "")).timestamp()


def leer(d):
    st = json.load(open(f"{d}/state.json", encoding="utf-8"))
    return list(csv.DictReader(open(f"{d}/shadow_closed.csv", newline="", encoding="utf-8"))), st


def metadatos(ids):
    def f(ch):
        out = []
        for cerrado in ("true", "false"):
            r, _ = pide(f"{GAMMA}/markets?limit=100&include_tag=true&closed={cerrado}" + "".join(f"&id={i}" for i in ch))
            out += r or []
            if len(out) >= len(ch):
                break
        return out
    ids = sorted(ids)
    with ThreadPoolExecutor(10) as ex:
        return {m["id"]: m for o in ex.map(f, [ids[i:i + 100] for i in range(0, len(ids), 100)]) for m in o}


def bajar(ventanas, meta):
    """ventanas: id -> (desde, hasta). Guarda [hora, es token 0, lado, acciones, precio]."""
    db = sqlite3.connect(CACHE); db.execute("create table if not exists v(id text primary key, js text)")
    hay = {r[0] for r in db.execute("select id from v")}
    falta = [i for i in ventanas if i in meta and i not in hay]

    def f(i):
        a, b = ventanas[i]; t0 = json.loads(meta[i]["clobTokenIds"])[0]
        v = ventas_desde(meta[i]["conditionId"], a)
        return i, None if v is None else [[x["timestamp"], x["token_id"] == t0, x["side"], x["size"], x["price"]] for x in v if x["timestamp"] <= b + 90000]
    with ThreadPoolExecutor(16) as ex:
        for n, (i, v) in enumerate(ex.map(f, falta)):
            if v is not None:
                db.execute("insert or replace into v values(?,?)", (i, json.dumps(v)))
            if n % 1000 == 0:
                db.commit(); print(f"ventas {n} de {len(falta)}", flush=True)
    db.commit()
    return db


def ventas_de(db, i, toks):
    r = db.execute("select js from v where id=?", (i,)).fetchone()
    return None if r is None else [dict(timestamp=t, token_id=toks[0 if z else 1], side=s, size=n, price=p) for t, z, s, n, p in json.loads(r[0])]


def lado(m, result, px, ventas):
    """El CSV viejo no guardo que resultado se compraba: se deduce del pago. En los anulados 50/50 (que son
    perdidas y no se pueden descartar) se deduce de la primera venta: el lado que cotizaba cerca de px."""
    pr = [float(x) for x in json.loads(m["outcomePrices"])]
    if pr[0] != pr[1]:
        return min((0, 1), key=lambda k: abs(pr[k] - result))
    if not ventas:
        return None
    p0 = ventas[0]["price"] if ventas[0]["token_id"] == json.loads(m["clobTokenIds"])[0] else 1 - ventas[0]["price"]
    return 0 if abs(p0 - px) <= abs(1 - p0 - px) else 1


def procesar(d, rows, st, meta, db):
    fines = [seg(r["ts"]) for r in st["runs"]]; out = []
    for r in rows:
        m = meta.get(r["id"]); ts = int(r["ts"]); px = float(r["px"])
        k = bisect.bisect_left(fines, ts); puesta = fines[k] if k < len(fines) and fines[k] - ts < 3600 else ts
        f = dict(r, placed_ts=puesta, punto_medio=r["touched"], estado="sin_dato", acciones=round(DOLARES / px, 4))
        if m:
            f.update(condition_id=m["conditionId"], event_id=((m.get("events") or [{}])[0]).get("id") or "", cat_nueva=clasifica(m), _m=m)
            juego = seg(m.get("gameStartTime")); fin = min(ts + VIDA, float(r["end_ts"]) + VIDA)
            f["vence_ts"] = juego if m.get("sportsMarketType") and juego and juego > puesta and juego < fin else fin
            v = ventas_de(db, r["id"], json.loads(m["clobTokenIds"]))
            s = lado(m, float(r["result"]), px, v)
            if v is not None and s is not None:
                f["token"] = json.loads(m["clobTokenIds"])[s]; f["tick"] = 0.001 if round(px * 100, 6) % 1 else float(m.get("orderPriceMinTickSize") or 0.001)
                a = lectura(v, f["token"], px, f["tick"], f["acciones"], puesta, f["vence_ts"])
                b = lectura(v, f["token"], px, f["tick"], f["acciones"], ts, ts + VIDA)
                f.update(estado="ok", vol_opt=round(a["vol_opt"], 2), vol_cons=round(a["vol_cons"], 2), llena_opt=int(a["t_opt"] is not None), llena_cons=int(a["t_cons"] is not None),
                         vol_opt_12h=round(b["vol_opt"], 2), llena_opt_12h=int(b["t_opt"] is not None), llena_cons_12h=int(b["t_cons"] is not None))
        out.append(f)
    return out


def optimo_en_mes1(f):
    """El optimo no existia en el mes 1: sus reglas, aplicadas a lo que anoto el base (que no miraba clima)."""
    h = (float(f["end_ts"]) - float(f["ts"])) / 3600; c = f.get("cat_nueva")
    return float(f["px"]) >= 0.97 and ((c in ("cripto", "otros") and 0 < h <= 24) or (c == "deportes" and 6 < h <= 24 and solo_ganador(f["_m"])))


def resumen(filas):
    ok = [f for f in filas if f["estado"] == "ok"]
    v = lambda k, L=ok: ventaja([f for f in L if f.get(k) == 1])
    r = dict(fecha=dt.datetime.now(dt.timezone.utc).strftime("%Y-%m-%d"), filas=len(filas), sin_dato=len(filas) - len(ok), todas=ventaja(ok), punto_medio=ventaja([f for f in ok if f["punto_medio"] == "1"]),
             optimista=v("llena_opt"), conservadora=v("llena_cons"), optimista_12h=v("llena_opt_12h"), conservadora_12h=v("llena_cons_12h"))
    r["veredicto"] = veredicto(r["optimista"], r["conservadora"])
    r["categorias"] = {c: dict(optimista=v("llena_opt", L), conservadora=v("llena_cons", L)) for c in sorted({f["cat_nueva"] for f in ok}) for L in [[f for f in ok if f["cat_nueva"] == c]]}
    return r


def main():
    datos = {d: leer(d) for d in CARPETAS}; ven = {}
    for rows, st in datos.values():
        for i, t in [(r["id"], int(r["ts"])) for r in rows] + [(c["id"], int(c["ts"])) for c in st["closed"]]:
            a, b = ven.get(i, (t, t)); ven[i] = (min(a, t), max(b, t))
    meta = metadatos(ven); db = bajar(ven, meta)
    os.makedirs(OUT, exist_ok=True); perfiles = {}
    for d, (rows, st) in datos.items():
        filas = procesar(d, rows, st, meta, db); perfiles[d] = resumen(filas)
        with open(f"{OUT}/{d.replace('data/', '').replace('/', '_')}.csv", "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, CAMPOS, extrasaction="ignore"); w.writeheader(); w.writerows(filas)
        if d == "data/paper":
            perfiles["optimo en mes 1 (simulado, sin clima)"] = resumen([f for f in filas if optimo_en_mes1(f)])
    json.dump(dict(perfiles=perfiles), open(f"{OUT}/resumen.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for d, r in perfiles.items():
        print(f"\n== {d}: {r['filas']} filas, {r['sin_dato']} sin dato -> {r['veredicto']}")
        for k in ("todas", "punto_medio", "optimista", "conservadora", "optimista_12h", "conservadora_12h"):
            print(f"   {k:17s} {texto(r[k])}")
        for c, x in r["categorias"].items():
            print(f"     {c:15s} opt {texto(x['optimista'])} | cons {texto(x['conservadora'])}")


if __name__ == "__main__":
    main()
