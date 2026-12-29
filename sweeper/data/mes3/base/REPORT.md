# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 3.4 de 28 | corridas: 92
- Dias efectivos (con datos para ver llenados): 3.4 de 3.4
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 119 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 92 corridas
- Capital inicial: $1,000.00 | valor actual: $1,020.99 | P&L: $+20.99 (+2.10%)
- Efectivo libre: $306.98 | en ordenes abiertas: $714.01 (14) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 110 colocadas, 18 llenadas, 2 que solo se habrian llenado en la lectura optimista, 78 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 13 | 98.14c | 100.00% | 77.2-100.0% | +1.86 pts | $+12.42 | 0.25 |
| post_fin_95_97 | 4 | 96.22c | 100.00% | 51.0-100.0% | +3.78 pts | $+7.90 | 0.62 |
| TOTAL | 18 | 97.75c | 100.00% | 82.4-100.0% | +2.25 pts | $+20.99 | 0.32 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 1197 | sin dato: 0 | abiertas: 564 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 537 | 162 | 99.02c | 99.63% | +0.60 pts | +0.08 a +1.13 | 2 |
| cripto_cierre | optimista | 119 | 53 | 98.57c | 98.32% | -0.25 pts | -2.63 a +2.12 | 2 |
| cripto_cierre | conservadora | 105 | 52 | 98.44c | 98.10% | -0.35 pts | -3.04 a +2.34 | 2 |
| deportes_previo | todas | 523 | 189 | 98.12c | 97.71% | -0.41 pts | -2.34 a +1.52 | 12 |
| deportes_previo | optimista | 30 | 27 | 98.17c | 100.00% | +1.83 pts | +1.52 a +2.14 | 0 |
| deportes_previo | conservadora | 28 | 27 | 98.10c | 100.00% | +1.90 pts | +1.56 a +2.24 | 0 |
| otros_cierre | todas | 107 | 35 | 98.86c | 100.00% | +1.14 pts | +0.96 a +1.33 | 0 |
| otros_cierre | optimista | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| otros_cierre | conservadora | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| post_fin_95_97 | todas | 30 | 21 | 96.02c | 100.00% | +3.98 pts | +3.71 a +4.25 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 1197 | 404 | 98.54c | 98.83% | +0.29 pts | -0.59 a +1.18 | 14 |
| TOTAL | optimista | 170 | 93 | 98.33c | 98.82% | +0.49 pts | -1.15 a +2.13 | 2 |
| TOTAL | conservadora | 153 | 91 | 98.23c | 98.69% | +0.46 pts | -1.36 a +2.28 | 2 |

Peores casos del registro sombra:

- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.8c -> pago 0.0 | deportes_previo | Spread: Kidderminster Harriers FC (-3.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Spurs (-31.5)
- 97.4c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET
- 97.4c -> pago 0.0 | deportes_previo | Tamworth FC vs. Kidderminster Harriers FC: O/U 6.5
- 97.3c -> pago 0.0 | deportes_previo | Spread: CD Santa Clara (-3.5)

## Veredicto

El periodo sigue abierto (3.4 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.49 pts (IC95 -1.15 a +2.13; n=170, 93 eventos, 2 perdidas)
- Conservadora: +0.46 pts (IC95 -1.36 a +2.28; n=153, 91 eventos, 2 perdidas)
