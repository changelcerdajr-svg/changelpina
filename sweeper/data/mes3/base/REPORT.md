# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 2.7 de 28 | corridas: 75
- Dias efectivos (con datos para ver llenados): 2.7 de 2.7
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 83 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 75 corridas
- Capital inicial: $1,000.00 | valor actual: $1,017.54 | P&L: $+17.54 (+1.75%)
- Efectivo libre: $354.43 | en ordenes abiertas: $508.39 (10) | en posiciones: $152.19 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 93 colocadas, 17 llenadas, 2 que solo se habrian llenado en la lectura optimista, 66 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 10 | 98.24c | 100.00% | 72.2-100.0% | +1.76 pts | $+9.04 | 0.21 |
| post_fin_95_97 | 3 | 96.60c | 100.00% | 43.8-100.0% | +3.40 pts | $+5.30 | 0.58 |
| TOTAL | 14 | 97.92c | 100.00% | 78.5-100.0% | +2.08 pts | $+15.00 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.53 | 95.1c | 99.0c | post_fin_95_97 |  | Will the highest temperature in Seattle be 58°F or higher on December 28? |
| $50.82 | 97.6c | 97.7c | deportes_previo |  | Melbourne Victory FC vs. Wellington Phoenix FC: O/U 6.5 |
| $50.83 | 97.4c | 98.3c | deportes_previo |  | Sharjah FC vs. Al-Nasr Dubai CSC: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 926 | sin dato: 0 | abiertas: 485 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 437 | 121 | 98.99c | 99.54% | +0.55 pts | -0.09 a +1.19 | 2 |
| cripto_cierre | optimista | 100 | 41 | 98.53c | 98.00% | -0.53 pts | -3.38 a +2.31 | 2 |
| cripto_cierre | conservadora | 86 | 40 | 98.37c | 97.67% | -0.70 pts | -4.00 a +2.61 | 2 |
| deportes_previo | todas | 375 | 143 | 98.08c | 97.60% | -0.48 pts | -2.94 a +1.99 | 9 |
| deportes_previo | optimista | 29 | 26 | 98.18c | 100.00% | +1.82 pts | +1.50 a +2.15 | 0 |
| deportes_previo | conservadora | 27 | 26 | 98.11c | 100.00% | +1.89 pts | +1.54 a +2.24 | 0 |
| otros_cierre | todas | 91 | 28 | 98.91c | 100.00% | +1.09 pts | +0.89 a +1.30 | 0 |
| otros_cierre | optimista | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| otros_cierre | conservadora | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| post_fin_95_97 | todas | 23 | 17 | 96.12c | 100.00% | +3.88 pts | +3.56 a +4.21 | 0 |
| post_fin_95_97 | optimista | 8 | 7 | 96.24c | 100.00% | +3.76 pts | +3.30 a +4.23 | 0 |
| post_fin_95_97 | conservadora | 7 | 6 | 96.34c | 100.00% | +3.66 pts | +3.18 a +4.13 | 0 |
| TOTAL | todas | 926 | 307 | 98.54c | 98.81% | +0.27 pts | -0.78 a +1.32 | 11 |
| TOTAL | optimista | 148 | 78 | 98.32c | 98.65% | +0.33 pts | -1.56 a +2.21 | 2 |
| TOTAL | conservadora | 131 | 76 | 98.20c | 98.47% | +0.27 pts | -1.86 a +2.40 | 2 |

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

El periodo sigue abierto (2.7 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.33 pts (IC95 -1.56 a +2.21; n=148, 78 eventos, 2 perdidas)
- Conservadora: +0.27 pts (IC95 -1.86 a +2.40; n=131, 76 eventos, 2 perdidas)
