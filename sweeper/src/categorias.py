"""Categoria de un mercado para el simulador. Primero los campos de Gamma (tipo de mercado deportivo,
tags, hora de partido) y solo si no hay tags, el texto. No usa ni cambia fetch_backtest.category(), que
se queda como estaba para poder reproducir el backtest viejo; de ahi solo se toma el reparto entre
politica, geopolitica, economia y otros, que no depende de lo que aqui se corrige."""
import re
from fetch_backtest import category

GANADOR = {"moneyline", "child_moneyline"}


def _tags(m):
    return {t.get("slug") if isinstance(t, dict) else t for t in m.get("tags") or []}


def _resto(q):
    """politica / geopolitica / economia / otros segun el texto, sin las palabras que desviaban a deportes o cripto."""
    limpio = re.sub(r" vs\.? |up or down|price of|\bsol\b|coinbase|netflix|nfl\b|nba\b", " ", q.lower())
    limpio = limpio.replace("inflation", "cpi")      # "inflation" contiene "nfl"
    c = category({"question": limpio})
    return c if c in ("politica", "geopolitica", "economia") else "otros"


def _por_texto(q):
    if re.search(r"temperature|°c|°f|\brain\b|\bsnow\b|precipitation|\bhurricane (?:season|landfall|form|make)", q):
        return "clima"
    if re.search(r"bitcoin|\bbtc\b|ethereum|\beth\b|solana|\bxrp\b|crypto|\bsol (?:up or down|above|below|price|reach|dip|hit)", q):
        return "cripto"
    if re.search(r"counter-strike|valorant|league of legends|\bdota\b|\bnba\b|\bnfl\b|\bmlb\b|\bnhl\b|\bufc\b|\btennis\b|premier league|"
                 r"la liga|serie a\b|\bo/u\b|^spread|handicap|win on 20\d\d-|end in a draw", q):
        return "deportes"
    return None


def clasifica(m):
    q = (m.get("question") or "").lower()
    tags = _tags(m)
    if q.startswith("exact score") or m.get("sportsMarketType") == "soccer_exact_score":
        return "marcador_exacto"
    if m.get("sportsMarketType"):
        return "deportes"
    if re.search(r"\btweets?\b|\bposts? \d|truth social", q):
        return "tuits"
    if tags & {"sports", "esports"}:
        return "deportes"
    if "weather" in tags:
        return "clima"
    if "crypto" in tags:
        return "cripto"
    if m.get("gameStartTime"):
        return "deportes"
    return (None if tags else _por_texto(q)) or _resto(q)


def solo_ganador(m):
    """Deportes: solo "quien gana" o empate. Si Gamma dice el tipo de mercado, manda; si no, el texto."""
    if m.get("sportsMarketType"):
        return m["sportsMarketType"] in GANADOR
    return not re.search(r"spread|handicap|o/u|over/under|\btotal|both teams|to score|first|exact score|half|corners|cards\b", (m.get("question") or "").lower())
