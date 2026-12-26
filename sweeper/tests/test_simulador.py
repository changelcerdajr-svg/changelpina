"""Pruebas con casos fijos, sin red:  cd sweeper && python3 -m unittest discover -s tests"""
import datetime as dt, importlib, json, os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "src"))
import api, categorias, medicion
from fetch_backtest import category


def venta(t, token, lado, n, p):
    return dict(timestamp=t, token_id=token, side=lado, size=n, price=p)


class Llenados(unittest.TestCase):
    """Compra limite de 50 acciones de A a 98.0c, tick 0.1c, viva en (100, 200]."""
    def lee(self, *v):
        return medicion.lectura([venta(*x) for x in v], "A", 0.98, 0.001, 50, 100, 200)

    def test_venta_al_limite_solo_cuenta_en_la_optimista(self):
        r = self.lee((150, "A", "SELL", 60, 0.98))
        self.assertEqual((r["t_opt"], r["t_cons"], r["vol_opt"], r["vol_cons"]), (150, None, 60, 0))

    def test_un_tick_por_debajo_cuenta_en_las_dos(self):
        r = self.lee((150, "A", "SELL", 60, 0.979))
        self.assertEqual((r["t_opt"], r["t_cons"]), (150, 150))

    def test_compra_del_token_contrario(self):
        self.assertEqual(self.lee((150, "B", "BUY", 60, 0.02))["t_opt"], 150)
        self.assertIsNone(self.lee((150, "B", "BUY", 60, 0.02))["t_cons"])
        self.assertEqual(self.lee((150, "B", "BUY", 60, 0.021))["t_cons"], 150)

    def test_lo_que_no_nos_llenaria(self):
        r = self.lee((150, "A", "BUY", 99, 0.97), (150, "B", "SELL", 99, 0.05), (150, "A", "SELL", 99, 0.981), (150, "B", "BUY", 99, 0.019))
        self.assertEqual((r["vol_opt"], r["vol_cons"]), (0, 0))

    def test_solo_dentro_de_la_vida_de_la_orden(self):
        r = self.lee((99, "A", "SELL", 99, 0.9), (100, "A", "SELL", 99, 0.9), (201, "A", "SELL", 99, 0.9))
        self.assertEqual(r["vol_opt"], 0)
        self.assertEqual(self.lee((200, "A", "SELL", 50, 0.9))["t_cons"], 200)

    def test_el_volumen_se_acumula_hasta_cubrir_la_orden(self):
        self.assertIsNone(self.lee((110, "A", "SELL", 49.9, 0.97))["t_opt"])
        r = self.lee((130, "B", "BUY", 30, 0.03), (110, "A", "SELL", 20, 0.98))
        self.assertEqual((r["t_opt"], r["t_cons"], r["vol_cons"]), (130, None, 30))


class Ventas(unittest.TestCase):
    def api(self, paginas):
        def pedir(url):
            i = int(url.split("cursor=c")[1]) if "cursor=c" in url else 0
            if paginas[i] is None:
                return None, 500
            return dict(data=[venta(t, "A", "SELL", 1, 0.9) for t in paginas[i]],
                        pagination=dict(has_more=i + 1 < len(paginas), next_cursor=f"c{i+1}" if i + 1 < len(paginas) else None)), 200
        return pedir

    def test_sigue_el_cursor_y_filtra_por_fecha(self):
        v = api.ventas_desde("x", 50, self.api([[90, 80], [70, 40], None]))    # la tercera pagina ya no hace falta
        self.assertEqual([x["timestamp"] for x in v], [70, 80, 90])

    def test_un_error_a_medias_es_sin_dato_y_no_lista_corta(self):
        self.assertIsNone(api.ventas_desde("x", 0, self.api([[90, 80], None])))
        self.assertEqual(api.ventas_desde("x", 0, self.api([[]])), [])


class Escaner(unittest.TestCase):
    A = dt.datetime(2026, 12, 26, 15, tzinfo=dt.timezone.utc)

    def corre(self, total, falla_offset=None, cursor=True):
        """Gamma falso: `total` mercados con la MISMA hora de fin, 422 a partir de offset 2001."""
        def pedir(url):
            if "/keyset" in url:
                if not cursor:
                    return None, 500
                i = int(url.split("after_cursor=")[1]) if "after_cursor" in url else 0
                return dict(markets=[dict(id=k) for k in range(i, min(i + 100, total))], next_cursor=str(i + 100) if i + 100 < total else None), 200
            off = int(url.split("offset=")[1].split("&")[0])
            if off > api.TOPE_OFFSET or off == falla_offset:
                return None, 422
            return [dict(id=k) for k in range(off, min(off + 100, total))], 200
        info = {}
        ms = api.mercados_ventana(self.A, self.A + dt.timedelta(hours=3), 1000, pedir, info)
        return len({m["id"] for m in ms}), info

    def test_lista_corta(self):
        self.assertEqual(self.corre(250), (250, dict(topes=0, cortadas=0, errores=0)))

    def test_vacia_no_es_error(self):
        self.assertEqual(self.corre(0), (0, dict(topes=0, cortadas=0, errores=0)))

    def test_mas_de_2100_con_la_misma_hora(self):
        self.assertEqual(self.corre(5052), (5052, dict(topes=1, cortadas=0, errores=0)))

    def test_error_queda_registrado(self):
        n, info = self.corre(900, falla_offset=300)
        self.assertEqual((n, info["errores"], info["cortadas"]), (300, 1, 1))

    def test_sin_cursor_divide_y_avisa_si_no_alcanza(self):
        n, info = self.corre(5052, cursor=False)
        self.assertEqual(n, 2100)
        self.assertGreater(info["cortadas"], 0)


class Categorias(unittest.TestCase):
    def c(self, q, tags=(), **k):
        return categorias.clasifica(dict(question=q, tags=[dict(slug=t) for t in tags], **k))

    def test_errores_reportados(self):
        self.assertEqual(self.c("USC Trojans vs. Miami Hurricanes (W)", ["sports"], sportsMarketType="moneyline"), "deportes")
        self.assertEqual(self.c('Will "Flower In A Hurricane" be #1?', ["music", "song"]), "otros")
        self.assertEqual(self.c("Next GPT Sol (6.3+) released by December 25, 2026?", ["ai", "gpt"]), "otros")
        self.assertEqual(self.c("NVIDIA (NVDA) Up or Down on November 12?", ["finance", "stocks"]), "otros")
        self.assertEqual(self.c("Gold (XAUUSD) Up or Down on November 12?", ["finance", "gold"]), "otros")
        self.assertEqual(self.c("S&P 500 (SPX) Up or Down on November 16?", ["finance", "indicies"]), "economia")
        self.assertEqual(self.c("Dune vs. Doomsday: Higher Rotten Tomatoes score?", ["movies"]), "otros")
        self.assertEqual(self.c('Will "Tyson Fury vs. Anthony Joshua" be the top global Netflix show?', ["netflix"]), "otros")
        self.assertEqual(self.c("Will UK annual inflation be between 3.1% and 3.3%?", ["uk", "cpi"]), "economia")

    def test_lo_que_ya_estaba_bien(self):
        self.assertEqual(self.c("Solana Up or Down - December 10, 2:15PM ET", ["crypto"]), "cripto")
        self.assertEqual(self.c("Will the highest temperature in Paris be 18°C?", ["weather"], gameStartTime="2026-10-07 12:00:00+00"), "clima")
        self.assertEqual(self.c("Exact Score: Chelsea FC 5 - 1 AFC Bournemouth?", ["sports"], sportsMarketType="soccer_exact_score"), "marcador_exacto")
        self.assertEqual(self.c("Will Elon Musk post 90-114 tweets?", ["pop-culture"]), "tuits")

    def test_sin_tags_usa_el_texto(self):
        self.assertEqual(self.c("Will Bitcoin reach $79,000?"), "cripto")
        self.assertEqual(self.c("Will Club Brugge KV win on 2026-10-13?"), "deportes")
        self.assertEqual(self.c("Will the lowest temperature in Madrid be 16°C?"), "clima")
        self.assertEqual(self.c("Next GPT Sol (6.3+) released?"), "otros")

    def test_solo_ganador(self):
        g = categorias.solo_ganador
        self.assertTrue(g(dict(question="Will First Vienna win on 2026-11-14?", sportsMarketType="moneyline")))
        self.assertFalse(g(dict(question="Patrick Mahomes: 2+ Touchdowns", sportsMarketType="two_plus_touchdowns")))
        self.assertFalse(g(dict(question="Spread: CF Cruz Azul (-3.5)")))

    def test_el_backtest_viejo_no_cambia(self):
        self.assertEqual(category(dict(question="NVIDIA (NVDA) Up or Down on November 12?")), "cripto")


class Veredicto(unittest.TestCase):
    def v(self, lo, hi, n=500):
        return dict(n=n, lo=lo, hi=hi, edge=(lo + hi) / 2)

    def test_reglas(self):
        f = medicion.veredicto
        self.assertEqual(f(self.v(0.1, 1), self.v(0.01, 1)), "Positivo")
        self.assertEqual(f(self.v(0.1, 1), self.v(0.0, 1)), "No concluyente")
        self.assertEqual(f(self.v(-0.1, 1), self.v(0.1, 1)), "No concluyente")
        self.assertEqual(f(self.v(-2, -0.1), self.v(-2, -0.1)), "Sin ventaja")
        self.assertEqual(f(self.v(0.1, 1, n=99), self.v(0.1, 1)), "No concluyente")
        self.assertEqual(f(None, None), "No concluyente")

    def test_ic_agrupado_por_evento(self):
        f = lambda i, ev: dict(px=0.98, result=0 if i < 5 else 1, event_id=ev, cat="deportes", end_ts=0)
        sueltos = medicion.ventaja([f(i, str(i)) for i in range(100)])
        juntos = medicion.ventaja([f(i, str(i // 5)) for i in range(100)])     # las 5 perdidas son del mismo evento
        self.assertAlmostEqual(sueltos["edge"], juntos["edge"])
        self.assertGreater(juntos["hi"] - juntos["lo"], 2 * (sueltos["hi"] - sueltos["lo"]))

    def test_grupo_de_filas_viejas(self):
        self.assertEqual(medicion.grupo(dict(cat="clima", end_ts="7200")), medicion.grupo(dict(cat="clima", end_ts="7300")))
        self.assertNotEqual(medicion.grupo(dict(cat="clima", end_ts="7200")), medicion.grupo(dict(cat="cripto", end_ts="7200")))


class Simulador(unittest.TestCase):
    """El ciclo completo de una orden en el modelo de ventas, con la API reemplazada."""
    def setUp(self):
        self.dir = tempfile.TemporaryDirectory()
        os.environ.update(PAPER_DIR=self.dir.name, MODELO="ventas", PROFILE="base")
        import paper
        self.p = importlib.reload(paper)
        self.st = self.p.load_state(); self.st["shadow"] = []; self.st["cash"] = 950.0
        self.st["orders"] = [dict(id="1", q="x", oid="1-0", cat="cripto", rule="cripto_cierre", event="9", event_id="9", side=0, condition_id="0x1", token="A",
                                  px=0.98, tick=0.001, shares=51.0, cost=50.0, placed_ts=1000.0, ts=990, end_ts=100000, game_ts=None)]

    def tearDown(self):
        self.dir.cleanup()
        for k in ("PAPER_DIR", "MODELO", "PROFILE"):
            os.environ.pop(k, None)

    def con(self, ventas):
        self.p.ventas_desde = lambda cid, desde: ventas

    def test_api_caida_no_cuenta_como_no_llenada(self):
        self.con(None); self.p.check_orders(self.st, 1000 + 13 * 3600)
        self.assertEqual((len(self.st["orders"]), self.st["cash"]), (1, 950.0))
        self.p.check_orders(self.st, 1000 + 40 * 3600)
        self.assertEqual((len(self.st["orders"]), self.st["cash"], self.st["stats"]["sin_dato"], self.st["stats"]["expired"]), (0, 1000.0, 1, 0))

    def test_se_llena_a_la_hora_de_la_venta(self):
        self.con([venta(2000, "A", "SELL", 60, 0.97)]); self.p.check_orders(self.st, 5000)
        self.assertEqual(self.st["positions"][0]["fill_ts"], 2000)

    def test_solo_optimista_caduca(self):
        self.con([venta(2000, "A", "SELL", 60, 0.98)]); self.p.check_orders(self.st, 1000 + 13 * 3600)
        self.assertEqual((self.st["stats"]["solo_optimista"], self.st["cash"]), (1, 1000.0))

    def test_deportes_se_cancela_al_empezar_el_partido(self):
        self.st["orders"][0].update(cat="deportes", game_ts=1500)
        self.con([venta(2000, "A", "SELL", 60, 0.5)]); self.p.check_orders(self.st, 3000)
        self.assertEqual((len(self.st["positions"]), self.st["stats"]["expired"]), (0, 1))

    def test_dias_efectivos_descuentan_el_hueco(self):
        h = lambda d, hh: dict(ts=f"2026-12-{d:02d}T{hh:02d}:00:00Z", equity=1)
        self.st.update(started="2026-12-14T00:00:00Z", runs=[h(d, x) for d in (14, 15, 16) for x in range(24)])
        self.assertAlmostEqual(self.p.dias_efectivos(self.st, self.p.parse_ts("2026-12-17T00:00:00Z")), 1 + 8.03 / 24, places=2)

    def test_reporte_no_dice_positivo_por_la_cartera(self):
        self.st.update(orders=[], cash=2000.0, runs=[dict(ts=self.st["started"], equity=2000)]); self.p.report(self.st)
        with open(self.p.REPORT, encoding="utf-8") as f:
            t = f.read()
        self.assertIn("**No concluyente**", t); self.assertNotIn("**Positivo**", t)


if __name__ == "__main__":
    unittest.main()
