"""Genera sweeper/dashboard.html: una pagina sola (se abre con doble clic) con el estado del simulador."""
import json, os, csv, sys, datetime as dt
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from medicion import ventaja

# El primero es el perfil vigente; los demas salen solo en la pestana Archivo.
PROFILES = [("base_m3", "data/mes3/base"),
            ("optimo", "data/mes2/optimo"), ("base", "data/mes2/base"), ("agresivo", "data/mes2/agresivo"),
            ("base_m1", "data/paper"), ("agresivo_m1", "data/paper_agresivo")]
TEMPLATE = "src/dashboard_template.html"
OUT = "dashboard.html"


def build(DIR, now, recalculo):
    if not os.path.exists(f"{DIR}/state.json"):
        return None
    st = json.load(open(f"{DIR}/state.json", encoding="utf-8"))
    started = dt.datetime.fromisoformat(st["started"].replace("Z", "+00:00"))
    # bitacora: ultimos eventos, con el nombre del mercado aunque el evento no lo traiga
    names, events = {}, []
    if os.path.exists(f"{DIR}/log.jsonl"):
        for line in open(f"{DIR}/log.jsonl", encoding="utf-8"):
            try:
                e = json.loads(line)
            except Exception:
                continue
            if e.get("q"):
                names[e.get("id")] = e["q"]
            events.append(dict(t=e["ts"], ev=e["ev"], q=e.get("q") or names.get(e.get("id"), ""), px=e.get("px"),
                               pnl=e.get("pnl"), result=e.get("result")))
    # registro sombra: ventaja medida. Manda la que usa ventas reales (lectura conservadora); si un perfil
    # viejo no tiene recalculo, se muestra la del punto medio y se avisa.
    v, fuente = None, "ventas"
    p = f"{DIR}/shadow_closed.csv"
    rec = recalculo.get(DIR)
    if rec:
        v = rec["conservadora"]
    elif os.path.exists(p):
        with open(p, newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f))
        if st.get("modelo") == "ventas":
            v = ventaja([r for r in rows if r["llena_cons"] == "1"])
        else:
            v, fuente = ventaja([r for r in rows if r["touched"] == "1"]), "punto medio"
    shadow = None
    if v and v["lo"] is not None:
        shadow = dict(fuente=fuente, n_t=v["n"], edge_t=round(v["edge"], 2), lo_t=round(v["lo"], 2), hi_t=round(v["hi"], 2), losses_t=v["perdidas"])
    eq = st["cash"] + sum(o["cost"] for o in st["orders"]) + sum(x["shares"] * x.get("mark", x["px"]) for x in st["positions"])
    slim = lambda x: dict(q=x["q"], px=x["px"], cost=x["cost"], rule=x["rule"])
    data = dict(
        started=st["started"], capital0=st["capital0"], equity=round(eq, 2),
        days=(now - started).total_seconds() / 86400, halted=st["halted"], modelo=st.get("modelo", "historial"), sorteo=50 if "agresivo" in DIR else 30,
        n_orders=len(st["orders"]), n_pos=len(st["positions"]), n_closed=len(st["closed"]),
        wins=sum(1 for c in st["closed"] if c["pnl"] >= 0), losses=sum(1 for c in st["closed"] if c["pnl"] < 0),
        runs=[[r["ts"], r["equity"]] for r in st["runs"]],
        positions=[slim(x) for x in st["positions"]], orders=[slim(x) for x in st["orders"]],
        closed=[dict(q=c["q"], px=c["px"], pnl=c["pnl"], rule=c["rule"]) for c in st["closed"][-12:][::-1]],
        events=events[-60:], shadow=shadow)
    return data


def main():
    now = dt.datetime.now(dt.timezone.utc)
    try:
        recalculo = json.load(open("data/recalculo/resumen.json", encoding="utf-8"))["perfiles"]
    except FileNotFoundError:
        recalculo = {}
    profiles = {k: d for k, d in ((k, build(p, now, recalculo)) for k, p in PROFILES) if d}
    data = dict(updated=now.strftime("%Y-%m-%dT%H:%M:%SZ"), profiles=profiles)
    html = open(TEMPLATE, encoding="utf-8").read().replace("__DATA__", json.dumps(data, ensure_ascii=False).replace("</", "<\\/"))
    open(OUT, "w", encoding="utf-8").write(html)
    print("dashboard.html actualizado")


if __name__ == "__main__":
    main()
