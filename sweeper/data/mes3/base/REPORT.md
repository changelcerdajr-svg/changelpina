# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 3.6 de 28 | corridas: 98
- Dias efectivos (con datos para ver llenados): 3.6 de 3.6
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 131 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 98 corridas
- Capital inicial: $1,000.00 | valor actual: $1,020.99 | P&L: $+20.99 (+2.10%)
- Efectivo libre: $408.72 | en ordenes abiertas: $612.27 (12) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 113 colocadas, 18 llenadas, 2 que solo se habrian llenado en la lectura optimista, 83 expiradas, 0 sin dato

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

- Resueltas: 1351 | sin dato: 0 | abiertas: 513 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 551 | 172 | 99.01c | 99.64% | +0.63 pts | +0.12 a +1.14 | 2 |
| cripto_cierre | optimista | 124 | 57 | 98.54c | 98.39% | -0.16 pts | -2.43 a +2.12 | 2 |
| cripto_cierre | conservadora | 110 | 56 | 98.42c | 98.18% | -0.24 pts | -2.80 a +2.33 | 2 |
| deportes_previo | todas | 659 | 225 | 98.14c | 97.72% | -0.41 pts | -2.08 a +1.25 | 15 |
| deportes_previo | optimista | 35 | 32 | 98.14c | 97.14% | -1.00 pts | -6.60 a +4.60 | 1 |
| deportes_previo | conservadora | 32 | 31 | 98.08c | 96.88% | -1.20 pts | -7.32 a +4.91 | 1 |
| otros_cierre | todas | 111 | 36 | 98.86c | 100.00% | +1.14 pts | +0.96 a +1.31 | 0 |
| otros_cierre | optimista | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| otros_cierre | conservadora | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| post_fin_95_97 | todas | 30 | 21 | 96.02c | 100.00% | +3.98 pts | +3.71 a +4.25 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 1351 | 451 | 98.50c | 98.74% | +0.24 pts | -0.61 a +1.08 | 17 |
| TOTAL | optimista | 180 | 102 | 98.31c | 98.33% | +0.02 pts | -1.88 a +1.92 | 3 |
| TOTAL | conservadora | 162 | 99 | 98.21c | 98.15% | -0.06 pts | -2.18 a +2.05 | 3 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.8c -> pago 0.0 | deportes_previo | Spread: Kidderminster Harriers FC (-3.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.7c -> pago 0.0 | deportes_previo | Spread: Sheffield Wednesday FC (-3.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Spurs (-31.5)
- 97.4c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET

## Veredicto

El periodo sigue abierto (3.6 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.02 pts (IC95 -1.88 a +1.92; n=180, 102 eventos, 3 perdidas)
- Conservadora: -0.06 pts (IC95 -2.18 a +2.05; n=162, 99 eventos, 3 perdidas)
