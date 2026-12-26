"""Acceso de solo lectura a las APIs publicas de Polymarket, distinguiendo SIEMPRE error de lista vacia."""
import datetime as dt, json, time, urllib.error, urllib.request

GAMMA = "https://gamma-api.polymarket.com"
VENTAS = "https://data-api.polymarket.com/v2/trades"
TOPE_OFFSET = 2000      # Gamma responde 422 a partir de offset 2001


def pide(url, tries=4):
    """(datos, codigo). datos es None si fallo; codigo es el HTTP, o 0 si no hubo respuesta."""
    cod = 0
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "sweeper-research"}), timeout=40) as r:
                return json.load(r), r.status
        except urllib.error.HTTPError as e:
            cod = e.code
            if 400 <= cod < 500 and cod != 429:     # un 4xx no se arregla reintentando
                return None, cod
        except Exception:
            cod = 0
        if i < tries - 1:
            time.sleep(1.5 * (i + 1))
    return None, cod


def ventas_desde(condition_id, desde, pedir=pide, max_paginas=300):
    """Ventas de un mercado (los dos tokens) con timestamp >= desde, de la mas vieja a la mas nueva.
    None si CUALQUIER pagina falla: una respuesta a medias no sirve para decir "no hubo ventas".

    La API ignora en silencio los filtros de fecha y de token: devuelve todo, de lo mas nuevo a lo mas
    viejo, asi que se filtra aqui y se deja de paginar al pasar de `desde`. Por defecto trae una fila por
    operacion, vista desde quien cruzo el libro (taker), que es justo lo que llenaria a una orden limite."""
    out, cursor = [], None
    for _ in range(max_paginas):
        r, _cod = pedir(f"{VENTAS}?condition_id={condition_id}&limit=1000" + (f"&cursor={cursor}" if cursor else ""))
        if not isinstance(r, dict) or not isinstance(r.get("data"), list):
            return None
        d = r["data"]
        out += [x for x in d if x["timestamp"] >= desde]
        pg = r.get("pagination") or {}
        if not pg.get("has_more") or (d and min(x["timestamp"] for x in d) < desde):
            return sorted(out, key=lambda x: x["timestamp"])
        if not pg.get("next_cursor") or pg["next_cursor"] == cursor:
            return None
        cursor = pg["next_cursor"]
    return None


def _iso(t):
    return t.strftime("%Y-%m-%dT%H:%M:%SZ")


def _por_cursor(q, pedir):
    out, cursor = [], None
    while True:
        r, _ = pedir(f"{GAMMA}/markets/keyset?limit=100&{q}" + (f"&after_cursor={cursor}" if cursor else ""))
        if not isinstance(r, dict) or not isinstance(r.get("markets"), list):
            return None
        out += r["markets"]
        sig = r.get("next_cursor")
        if not sig or not r["markets"]:
            return out
        if sig == cursor:
            return None
        cursor = sig


def mercados_ventana(a, b, min_liq, pedir=pide, info=None):
    """Mercados abiertos cuya fecha de fin cae en [a, b]. Anota en `info`:
      topes    ventanas que llegaron al limite de offset (antes se cortaban ahi sin avisar)
      cortadas ventanas que quedaron incompletas aun asi
      errores  pedidos fallidos (no son "lista vacia")
    Al llegar al tope usa el paginado por cursor. Dividir la ventana es el plan B: no siempre alcanza,
    porque llega a haber mas de 5,000 mercados con exactamente la misma fecha de fin."""
    info = info if info is not None else {}
    for k in ("topes", "cortadas", "errores"):
        info.setdefault(k, 0)
    q = f"closed=false&include_tag=true&end_date_min={_iso(a)}&end_date_max={_iso(b)}&liquidity_num_min={min_liq}"
    out = []
    for off in range(0, TOPE_OFFSET + 1, 100):
        ms, _ = pedir(f"{GAMMA}/markets?limit=100&offset={off}&{q}")
        if not isinstance(ms, list):
            info["errores"] += 1
            info["cortadas"] += 1
            return out
        out += ms
        if len(ms) < 100:
            return out
    info["topes"] += 1
    todo = _por_cursor(q, pedir)
    if todo is not None:
        return todo
    info["errores"] += 1
    if b - a > dt.timedelta(minutes=1):
        mid = a + dt.timedelta(seconds=int((b - a).total_seconds()) // 2)
        return mercados_ventana(a, mid, min_liq, pedir, info) + mercados_ventana(mid, b, min_liq, pedir, info)
    info["cortadas"] += 1
    return out
