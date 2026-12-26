"""Medicion con ventas reales: llenado de una orden limite, IC95 agrupado y veredicto. Sin red."""
import math
from collections import defaultdict

EPS = 1e-6


def lectura(ventas, token, px, tick, acciones, desde, hasta):
    """Cuanto se vendio al alcance de una compra limite de `token` a `px`, viva en (desde, hasta].
    Cuenta SELL de nuestro token a precio <= limite y BUY del token contrario a >= 1 - limite.
      optimista    ventas al limite o mejor (supone que estabamos primeros en la fila)
      conservadora ventas al menos 1 tick por debajo (para llegar ahi, nuestro nivel ya se habia agotado)
    t_opt y t_cons son la hora en que el volumen acumulado cubre `acciones`, o None."""
    r = dict(vol_opt=0.0, vol_cons=0.0, t_opt=None, t_cons=None)
    for v in sorted(ventas, key=lambda x: x["timestamp"]):
        if not desde < v["timestamp"] <= hasta:
            continue
        propio = v["token_id"] == token
        if v["side"] != ("SELL" if propio else "BUY"):
            continue
        p = v["price"] if propio else 1 - v["price"]
        for k, lim in (("opt", px), ("cons", px - tick)):
            if p <= lim + EPS:
                r["vol_" + k] += v["size"]
                if r["t_" + k] is None and r["vol_" + k] >= acciones - EPS:
                    r["t_" + k] = v["timestamp"]
    return r


def grupo(fila):
    """Mercados del mismo evento no son independientes. Sin event_id: categoria y hora de cierre."""
    return f"e{fila['event_id']}" if fila.get("event_id") else f"{fila['cat']}|{int(float(fila['end_ts'])) // 3600}"


def ventaja(filas):
    """Media de pago - precio, en puntos, con IC95 de error estandar agrupado. None si no hay filas."""
    if not filas:
        return None
    e = [float(f["result"]) - float(f["px"]) for f in filas]
    n = len(e); m = sum(e) / n
    g = defaultdict(float)
    for f, x in zip(filas, e):
        g[grupo(f)] += x - m
    k = len(g)
    se = math.sqrt(sum(v * v for v in g.values()) * k / (k - 1)) / n if k > 1 else None
    return dict(n=n, eventos=k, precio=100 * sum(float(f["px"]) for f in filas) / n, edge=100 * m,
                lo=None if se is None else 100 * (m - 1.96 * se), hi=None if se is None else 100 * (m + 1.96 * se),
                perdidas=sum(float(f["result"]) < 1 for f in filas))


def veredicto(opt, cons, min_n=100):
    """Decide solo con el registro sombra medido con ventas reales, nunca con la cartera.
    Exige que las dos lecturas coincidan para afirmar algo en cualquier sentido."""
    if not opt or not cons or min(opt["n"], cons["n"]) < min_n or None in (opt["lo"], cons["lo"]):
        return "No concluyente"
    if opt["lo"] > 0 and cons["lo"] > 0:
        return "Positivo"
    if opt["hi"] < 0 and cons["hi"] < 0:
        return "Sin ventaja"
    return "No concluyente"


def texto(v):
    if not v:
        return "sin filas"
    ic = "sin IC" if v["lo"] is None else f"IC95 {v['lo']:+.2f} a {v['hi']:+.2f}"
    return f"{v['edge']:+.2f} pts ({ic}; n={v['n']}, {v['eventos']} eventos, {v['perdidas']} perdidas)"
