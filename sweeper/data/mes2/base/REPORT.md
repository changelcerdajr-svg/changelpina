# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 22.0 de 28 | corridas: 572
- Dias efectivos (con datos para ver llenados): 17.4 de 22.0
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 289 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 180 corridas
- Capital inicial: $1,000.00 | valor actual: $1,061.23 | P&L: $+61.23 (+6.12%)
- Efectivo libre: $426.07 | en ordenes abiertas: $370.82 (7) | en posiciones: $265.09 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 821 colocadas, 152 llenadas, 377 tocadas sin llenarse (sorteo 30%), 285 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 44 | 98.99c | 97.57% | 88.2-99.6% | -1.42 pts | $-33.09 | 0.21 |
| deportes_previo | 64 | 98.15c | 100.00% | 94.3-100.0% | +1.85 pts | $+61.35 | 0.26 |
| otros_cierre | 30 | 99.03c | 100.00% | 88.6-100.0% | +0.97 pts | $+15.22 | 0.33 |
| post_fin_95_97 | 9 | 96.23c | 100.00% | 70.1-100.0% | +3.77 pts | $+18.50 | 0.59 |
| TOTAL | 147 | 98.46c | 99.27% | 96.2-99.9% | +0.81 pts | $+61.99 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 97.9c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $52.70 | 98.5c | 98.5c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $52.96 | 97.2c | 97.4c | deportes_previo |  | Wellington Phoenix FC vs. Newcastle United Jets FC: O/U 0.5 |
| $51.24 | 99.4c | 99.4c | otros_cierre |  | Will Glean's valuation hit (LOW) $5.5B by December 31? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 10742 | sin dato: 0 | abiertas: 887 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3661 | 191 | 98.88c | 99.48% | +0.60 pts | +0.26 a +0.95 | 19 |
| cripto_cierre | tocadas | 2234 | 149 | 98.67c | 99.15% | +0.48 pts | -0.09 a +1.06 | 19 |
| deportes_previo | todas | 4378 | 344 | 98.14c | 98.48% | +0.34 pts | -0.10 a +0.77 | 69 |
| deportes_previo | tocadas | 3424 | 330 | 98.00c | 98.26% | +0.26 pts | -0.27 a +0.79 | 62 |
| otros_cierre | todas | 2607 | 86 | 99.02c | 99.73% | +0.72 pts | +0.21 a +1.22 | 7 |
| otros_cierre | tocadas | 1434 | 78 | 98.74c | 99.58% | +0.85 pts | +0.16 a +1.54 | 6 |
| post_fin_95_97 | todas | 96 | 47 | 96.09c | 100.00% | +3.91 pts | +3.77 a +4.05 | 0 |
| post_fin_95_97 | tocadas | 78 | 43 | 96.13c | 100.00% | +3.87 pts | +3.74 a +4.00 | 0 |
| TOTAL | todas | 10742 | 638 | 98.59c | 99.14% | +0.55 pts | +0.31 a +0.79 | 95 |
| TOTAL | tocadas | 7170 | 574 | 98.33c | 98.82% | +0.49 pts | +0.15 a +0.83 | 87 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 99.0c -> pago 0.0 | deportes_previo | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | Spread: TOP Oss (-3.5)
- 98.8c -> pago 0.0 | cripto_cierre | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | deportes_previo | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.7c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $50,000 on December 30?
- 98.6c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $49,000 on December 22?

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: +0.59 pts (IC95 -0.13 a +1.31; n=931, 451 eventos, 10 perdidas)
- Conservadora: +0.55 pts (IC95 -0.22 a +1.32; n=869, 428 eventos, 10 perdidas)
