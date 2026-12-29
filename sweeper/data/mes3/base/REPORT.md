# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 2.9 de 28 | corridas: 78
- Dias efectivos (con datos para ver llenados): 2.9 de 2.9
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 88 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 78 corridas
- Capital inicial: $1,000.00 | valor actual: $1,018.20 | P&L: $+18.20 (+1.82%)
- Efectivo libre: $408.02 | en ordenes abiertas: $507.93 (10) | en posiciones: $101.65 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 94 colocadas, 17 llenadas, 2 que solo se habrian llenado en la lectura optimista, 67 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 10 | 98.24c | 100.00% | 72.2-100.0% | +1.76 pts | $+9.04 | 0.21 |
| post_fin_95_97 | 4 | 96.22c | 100.00% | 51.0-100.0% | +3.78 pts | $+7.90 | 0.62 |
| TOTAL | 15 | 97.73c | 100.00% | 79.6-100.0% | +2.27 pts | $+17.60 | 0.31 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.82 | 97.6c | 97.8c | deportes_previo |  | Melbourne Victory FC vs. Wellington Phoenix FC: O/U 6.5 |
| $50.83 | 97.4c | 98.4c | deportes_previo |  | Sharjah FC vs. Al-Nasr Dubai CSC: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 941 | sin dato: 0 | abiertas: 514 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 444 | 128 | 98.99c | 99.55% | +0.56 pts | -0.07 a +1.19 | 2 |
| cripto_cierre | optimista | 101 | 42 | 98.54c | 98.02% | -0.52 pts | -3.34 a +2.29 | 2 |
| cripto_cierre | conservadora | 87 | 41 | 98.38c | 97.70% | -0.68 pts | -3.95 a +2.59 | 2 |
| deportes_previo | todas | 376 | 144 | 98.08c | 97.61% | -0.47 pts | -2.93 a +1.99 | 9 |
| deportes_previo | optimista | 29 | 26 | 98.18c | 100.00% | +1.82 pts | +1.50 a +2.15 | 0 |
| deportes_previo | conservadora | 27 | 26 | 98.11c | 100.00% | +1.89 pts | +1.54 a +2.24 | 0 |
| otros_cierre | todas | 96 | 28 | 98.88c | 100.00% | +1.12 pts | +0.92 a +1.32 | 0 |
| otros_cierre | optimista | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| otros_cierre | conservadora | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| post_fin_95_97 | todas | 25 | 19 | 96.06c | 100.00% | +3.94 pts | +3.63 a +4.26 | 0 |
| post_fin_95_97 | optimista | 9 | 8 | 96.11c | 100.00% | +3.89 pts | +3.40 a +4.38 | 0 |
| post_fin_95_97 | conservadora | 8 | 7 | 96.19c | 100.00% | +3.81 pts | +3.29 a +4.34 | 0 |
| TOTAL | todas | 941 | 317 | 98.54c | 98.83% | +0.29 pts | -0.73 a +1.32 | 11 |
| TOTAL | optimista | 150 | 80 | 98.31c | 98.67% | +0.36 pts | -1.50 a +2.22 | 2 |
| TOTAL | conservadora | 133 | 78 | 98.19c | 98.50% | +0.31 pts | -1.79 a +2.41 | 2 |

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

El periodo sigue abierto (2.9 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.36 pts (IC95 -1.50 a +2.22; n=150, 80 eventos, 2 perdidas)
- Conservadora: +0.31 pts (IC95 -1.79 a +2.41; n=133, 78 eventos, 2 perdidas)
