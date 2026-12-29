# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 3.3 de 28 | corridas: 91
- Dias efectivos (con datos para ver llenados): 3.3 de 3.3
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 117 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 91 corridas
- Capital inicial: $1,000.00 | valor actual: $1,020.34 | P&L: $+20.34 (+2.03%)
- Efectivo libre: $306.28 | en ordenes abiertas: $662.96 (13) | en posiciones: $50.97 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 109 colocadas, 18 llenadas, 2 que solo se habrian llenado en la lectura optimista, 78 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 12 | 98.12c | 100.00% | 75.7-100.0% | +1.88 pts | $+11.64 | 0.24 |
| post_fin_95_97 | 4 | 96.22c | 100.00% | 51.0-100.0% | +3.78 pts | $+7.90 | 0.62 |
| TOTAL | 17 | 97.71c | 100.00% | 81.6-100.0% | +2.29 pts | $+20.21 | 0.32 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.97 | 98.5c | 98.8c | deportes_previo |  | Spread: Hull City AFC (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 1099 | sin dato: 0 | abiertas: 654 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 534 | 159 | 99.02c | 99.63% | +0.61 pts | +0.08 a +1.13 | 2 |
| cripto_cierre | optimista | 119 | 53 | 98.57c | 98.32% | -0.25 pts | -2.63 a +2.12 | 2 |
| cripto_cierre | conservadora | 105 | 52 | 98.44c | 98.10% | -0.35 pts | -3.04 a +2.34 | 2 |
| deportes_previo | todas | 430 | 162 | 98.09c | 97.44% | -0.65 pts | -2.88 a +1.59 | 11 |
| deportes_previo | optimista | 29 | 26 | 98.18c | 100.00% | +1.82 pts | +1.50 a +2.15 | 0 |
| deportes_previo | conservadora | 27 | 26 | 98.11c | 100.00% | +1.89 pts | +1.54 a +2.24 | 0 |
| otros_cierre | todas | 105 | 33 | 98.85c | 100.00% | +1.15 pts | +0.96 a +1.33 | 0 |
| otros_cierre | optimista | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| otros_cierre | conservadora | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| post_fin_95_97 | todas | 30 | 21 | 96.02c | 100.00% | +3.98 pts | +3.71 a +4.25 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 1099 | 372 | 98.56c | 98.82% | +0.26 pts | -0.65 a +1.18 | 13 |
| TOTAL | optimista | 169 | 92 | 98.33c | 98.82% | +0.48 pts | -1.17 a +2.13 | 2 |
| TOTAL | conservadora | 152 | 90 | 98.23c | 98.68% | +0.45 pts | -1.38 a +2.29 | 2 |

Peores casos del registro sombra:

- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.8c -> pago 0.0 | deportes_previo | Spread: Kidderminster Harriers FC (-3.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Spurs (-31.5)
- 97.4c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET
- 97.4c -> pago 0.0 | deportes_previo | Tamworth FC vs. Kidderminster Harriers FC: O/U 6.5
- 97.3c -> pago 0.0 | deportes_previo | Spread: CD Santa Clara (-3.5)
- 97.1c -> pago 0.0 | deportes_previo | Hampton & Richmond Borough vs. Hemel Hempstead Town: O/U 6.5

## Veredicto

El periodo sigue abierto (3.3 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.48 pts (IC95 -1.17 a +2.13; n=169, 92 eventos, 2 perdidas)
- Conservadora: +0.45 pts (IC95 -1.38 a +2.29; n=152, 90 eventos, 2 perdidas)
