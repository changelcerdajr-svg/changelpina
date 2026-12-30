# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 3.5 de 28 | corridas: 96
- Dias efectivos (con datos para ver llenados): 3.5 de 3.5
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 128 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 96 corridas
- Capital inicial: $1,000.00 | valor actual: $1,020.99 | P&L: $+20.99 (+2.10%)
- Efectivo libre: $408.75 | en ordenes abiertas: $612.23 (12) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 112 colocadas, 18 llenadas, 2 que solo se habrian llenado en la lectura optimista, 82 expiradas, 0 sin dato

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

- Resueltas: 1329 | sin dato: 0 | abiertas: 524 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 549 | 172 | 99.01c | 99.64% | +0.63 pts | +0.12 a +1.14 | 2 |
| cripto_cierre | optimista | 123 | 57 | 98.55c | 98.37% | -0.17 pts | -2.47 a +2.12 | 2 |
| cripto_cierre | conservadora | 109 | 56 | 98.42c | 98.17% | -0.26 pts | -2.84 a +2.33 | 2 |
| deportes_previo | todas | 639 | 214 | 98.15c | 97.65% | -0.50 pts | -2.21 a +1.21 | 15 |
| deportes_previo | optimista | 34 | 31 | 98.18c | 97.06% | -1.12 pts | -6.88 a +4.65 | 1 |
| deportes_previo | conservadora | 31 | 30 | 98.11c | 96.77% | -1.34 pts | -7.65 a +4.97 | 1 |
| otros_cierre | todas | 111 | 36 | 98.86c | 100.00% | +1.14 pts | +0.96 a +1.31 | 0 |
| otros_cierre | optimista | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| otros_cierre | conservadora | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| post_fin_95_97 | todas | 30 | 21 | 96.02c | 100.00% | +3.98 pts | +3.71 a +4.25 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 1329 | 440 | 98.52c | 98.72% | +0.20 pts | -0.65 a +1.06 | 17 |
| TOTAL | optimista | 178 | 101 | 98.32c | 98.31% | -0.01 pts | -1.93 a +1.92 | 3 |
| TOTAL | conservadora | 160 | 98 | 98.22c | 98.12% | -0.10 pts | -2.23 a +2.04 | 3 |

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

El periodo sigue abierto (3.5 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.01 pts (IC95 -1.93 a +1.92; n=178, 101 eventos, 3 perdidas)
- Conservadora: -0.10 pts (IC95 -2.23 a +2.04; n=160, 98 eventos, 3 perdidas)
