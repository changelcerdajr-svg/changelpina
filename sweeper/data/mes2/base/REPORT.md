# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 16.2 de 28 | corridas: 414
- Dias efectivos (con datos para ver llenados): 11.5 de 16.2
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 33 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 22 corridas
- Capital inicial: $1,000.00 | valor actual: $1,083.76 | P&L: $+83.76 (+8.38%)
- Efectivo libre: $433.96 | en ordenes abiertas: $433.25 (8) | en posiciones: $216.31 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 621 colocadas, 109 llenadas, 273 tocadas sin llenarse (sorteo 30%), 231 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 35 | 98.94c | 100.00% | 90.1-100.0% | +1.06 pts | $+19.55 | 0.19 |
| deportes_previo | 38 | 98.08c | 100.00% | 90.8-100.0% | +1.92 pts | $+38.74 | 0.28 |
| otros_cierre | 26 | 99.03c | 100.00% | 87.1-100.0% | +0.97 pts | $+13.13 | 0.30 |
| post_fin_95_97 | 6 | 96.29c | 100.00% | 61.0-100.0% | +3.71 pts | $+12.10 | 0.64 |
| TOTAL | 105 | 98.50c | 100.00% | 96.5-100.0% | +1.50 pts | $+83.52 | 0.27 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.10 | 99.6c | 99.5c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 26, 2026? |
| $54.01 | 99.5c | 99.7c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.10 | 99.5c | 99.7c | otros_cierre |  | Will the next GPT Sol model (6.3+) be released on December 26, 2026? |
| $54.10 | 99.6c | 99.8c | cripto_cierre |  | Will Bitcoin reach $53,000 on December 26? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 6017 | sin dato: 0 | abiertas: 392 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2244 | 136 | 98.75c | 99.60% | +0.85 pts | +0.47 a +1.23 | 9 |
| cripto_cierre | tocadas | 1595 | 111 | 98.62c | 99.44% | +0.82 pts | +0.27 a +1.36 | 9 |
| deportes_previo | todas | 2948 | 255 | 98.10c | 98.59% | +0.49 pts | -0.02 a +1.00 | 43 |
| deportes_previo | tocadas | 2436 | 244 | 97.99c | 98.42% | +0.43 pts | -0.18 a +1.03 | 40 |
| otros_cierre | todas | 770 | 58 | 98.89c | 99.87% | +0.98 pts | +0.69 a +1.27 | 1 |
| otros_cierre | tocadas | 524 | 51 | 98.72c | 99.81% | +1.09 pts | +0.69 a +1.49 | 1 |
| post_fin_95_97 | todas | 55 | 27 | 96.20c | 100.00% | +3.80 pts | +3.62 a +3.99 | 0 |
| post_fin_95_97 | tocadas | 44 | 25 | 96.20c | 100.00% | +3.80 pts | +3.61 a +3.99 | 0 |
| TOTAL | todas | 6017 | 460 | 98.43c | 99.14% | +0.72 pts | +0.43 a +1.01 | 53 |
| TOTAL | tocadas | 4599 | 417 | 98.27c | 98.95% | +0.67 pts | +0.30 a +1.05 | 50 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | Spread: TOP Oss (-3.5)
- 98.8c -> pago 0.0 | cripto_cierre | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | deportes_previo | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.6c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $49,000 on December 22?
- 98.5c -> pago 0.0 | cripto_cierre | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.4c -> pago 0.0 | cripto_cierre | SpaceX (SPCX) Up or Down - December 21, 12:15PM-12:30PM ET

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: +0.59 pts (IC95 -0.13 a +1.31; n=931, 451 eventos, 10 perdidas)
- Conservadora: +0.55 pts (IC95 -0.22 a +1.32; n=869, 428 eventos, 10 perdidas)
