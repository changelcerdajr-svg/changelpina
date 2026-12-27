# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 16.3 de 28 | corridas: 416
- Dias efectivos (con datos para ver llenados): 11.6 de 16.3
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 35 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 24 corridas
- Capital inicial: $1,000.00 | valor actual: $1,006.58 | P&L: $+6.58 (+0.66%)
- Efectivo libre: $403.66 | en ordenes abiertas: $502.45 (10) | en posiciones: $100.55 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 649 colocadas, 101 llenadas, 238 tocadas sin llenarse (sorteo 30%), 300 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 19 | 98.85c | 94.58% | 75.4-99.1% | -4.27 pts | $-40.92 | 0.86 |
| cripto_cierre | 29 | 99.10c | 100.00% | 88.3-100.0% | +0.90 pts | $+13.17 | 0.20 |
| deportes_ganador | 27 | 98.16c | 100.00% | 87.5-100.0% | +1.84 pts | $+25.30 | 0.48 |
| otros_cierre | 24 | 99.21c | 100.00% | 86.2-100.0% | +0.79 pts | $+9.11 | 0.67 |
| TOTAL | 99 | 98.82c | 98.96% | 94.5-99.8% | +0.14 pts | $+6.65 | 0.52 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.28 | 99.6c | 99.5c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 26, 2026? |
| $50.27 | 99.5c | 99.5c | clima_cierre |  | Will the highest temperature in London be 10°C on December 27? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 7055 | sin dato: 0 | abiertas: 645 | abiertas mas de 7 dias despues de su fecha de fin: 1
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 3477 | 42 | 99.01c | 99.17% | +0.16 pts | -0.11 a +0.43 | 29 |
| clima_cierre | tocadas | 1908 | 40 | 98.76c | 98.58% | -0.18 pts | -0.63 a +0.27 | 27 |
| cripto_cierre | todas | 2460 | 172 | 98.78c | 99.63% | +0.85 pts | +0.50 a +1.21 | 9 |
| cripto_cierre | tocadas | 1738 | 121 | 98.66c | 99.48% | +0.82 pts | +0.32 a +1.33 | 9 |
| deportes_ganador | todas | 357 | 134 | 98.41c | 99.44% | +1.03 pts | +0.26 a +1.81 | 2 |
| deportes_ganador | tocadas | 257 | 116 | 98.25c | 99.61% | +1.36 pts | +0.58 a +2.13 | 1 |
| otros_cierre | todas | 761 | 58 | 98.89c | 100.00% | +1.11 pts | +0.97 a +1.25 | 0 |
| otros_cierre | tocadas | 520 | 53 | 98.72c | 100.00% | +1.28 pts | +1.18 a +1.39 | 0 |
| TOTAL | todas | 7055 | 406 | 98.89c | 99.43% | +0.55 pts | +0.33 a +0.76 | 40 |
| TOTAL | tocadas | 4423 | 330 | 98.69c | 99.16% | +0.48 pts | +0.16 a +0.79 | 37 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Shanghai be 9°C on December 17?
- 99.1c -> pago 0.0 | clima_cierre | Will the highest temperature in Paris be 11°C on December 25?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in New York City be between 52°F and 53°F on December 25?
- 98.8c -> pago 0.0 | cripto_cierre | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | clima_cierre | Will the highest temperature in Lucknow be 19°C on December 14?

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: -0.64 pts (IC95 -1.37 a +0.09; n=1571, 795 eventos, 32 perdidas)
- Conservadora: -0.76 pts (IC95 -1.55 a +0.03; n=1454, 752 eventos, 32 perdidas)
