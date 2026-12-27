# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 16.9 de 28 | corridas: 433
- Dias efectivos (con datos para ver llenados): 12.2 de 16.9
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 58 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 41 corridas
- Capital inicial: $1,000.00 | valor actual: $1,089.34 | P&L: $+89.34 (+8.93%)
- Efectivo libre: $273.59 | en ordenes abiertas: $489.10 (9) | en posiciones: $325.53 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 651 colocadas, 118 llenadas, 289 tocadas sin llenarse (sorteo 30%), 235 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 37 | 98.98c | 100.00% | 90.6-100.0% | +1.02 pts | $+19.88 | 0.20 |
| deportes_previo | 41 | 98.05c | 100.00% | 91.4-100.0% | +1.95 pts | $+42.63 | 0.27 |
| otros_cierre | 28 | 99.07c | 100.00% | 87.9-100.0% | +0.93 pts | $+13.62 | 0.33 |
| post_fin_95_97 | 6 | 96.29c | 100.00% | 61.0-100.0% | +3.71 pts | $+12.10 | 0.64 |
| TOTAL | 112 | 98.52c | 100.00% | 96.7-100.0% | +1.48 pts | $+88.22 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 99.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $54.29 | 96.5c | 98.1c | post_fin_95_97 |  | Will the highest temperature in Los Angeles be between 68°F and 69°F on December |
| $54.29 | 97.8c | 97.8c | deportes_previo |  | Spread: Difaâ Hassani El Jadida (-2.5) |
| $54.41 | 97.1c | 97.1c | cripto_cierre |  | Solana Up or Down - December 27, 12:00PM-4:00PM ET |
| $54.34 | 99.0c | 99.2c | cripto_cierre |  | Will Bitcoin reach $54,000 December 21-27? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 6284 | sin dato: 0 | abiertas: 386 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2367 | 143 | 98.76c | 99.62% | +0.86 pts | +0.49 a +1.22 | 9 |
| cripto_cierre | tocadas | 1671 | 115 | 98.63c | 99.46% | +0.83 pts | +0.31 a +1.35 | 9 |
| deportes_previo | todas | 3077 | 267 | 98.11c | 98.62% | +0.51 pts | +0.02 a +1.00 | 44 |
| deportes_previo | tocadas | 2515 | 255 | 97.99c | 98.43% | +0.43 pts | -0.16 a +1.03 | 41 |
| otros_cierre | todas | 776 | 60 | 98.89c | 99.87% | +0.98 pts | +0.70 a +1.27 | 1 |
| otros_cierre | tocadas | 525 | 52 | 98.72c | 99.81% | +1.09 pts | +0.69 a +1.49 | 1 |
| post_fin_95_97 | todas | 64 | 29 | 96.16c | 100.00% | +3.84 pts | +3.66 a +4.02 | 0 |
| post_fin_95_97 | tocadas | 51 | 26 | 96.20c | 100.00% | +3.80 pts | +3.64 a +3.97 | 0 |
| TOTAL | todas | 6284 | 482 | 98.43c | 99.16% | +0.73 pts | +0.45 a +1.01 | 54 |
| TOTAL | tocadas | 4762 | 434 | 98.28c | 98.96% | +0.68 pts | +0.32 a +1.05 | 51 |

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
