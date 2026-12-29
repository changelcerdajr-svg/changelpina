# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 3.0 de 28 | corridas: 83
- Dias efectivos (con datos para ver llenados): 3.0 de 3.0
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 97 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 83 corridas
- Capital inicial: $1,000.00 | valor actual: $1,016.84 | P&L: $+16.84 (+1.68%)
- Efectivo libre: $409.00 | en ordenes abiertas: $508.05 (10) | en posiciones: $101.80 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 96 colocadas, 18 llenadas, 2 que solo se habrian llenado en la lectura optimista, 68 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 11 | 98.18c | 100.00% | 74.1-100.0% | +1.82 pts | $+10.29 | 0.22 |
| post_fin_95_97 | 4 | 96.22c | 100.00% | 51.0-100.0% | +3.78 pts | $+7.90 | 0.62 |
| TOTAL | 16 | 97.72c | 100.00% | 80.6-100.0% | +2.28 pts | $+18.85 | 0.31 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.83 | 97.4c | 93.5c | deportes_previo |  | Sharjah FC vs. Al-Nasr Dubai CSC: O/U 6.5 |
| $50.97 | 98.5c | 98.5c | deportes_previo |  | Spread: Hull City AFC (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 960 | sin dato: 0 | abiertas: 592 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 456 | 137 | 99.00c | 99.56% | +0.56 pts | -0.05 a +1.18 | 2 |
| cripto_cierre | optimista | 104 | 44 | 98.56c | 98.08% | -0.48 pts | -3.22 a +2.25 | 2 |
| cripto_cierre | conservadora | 90 | 43 | 98.41c | 97.78% | -0.63 pts | -3.79 a +2.53 | 2 |
| deportes_previo | todas | 379 | 145 | 98.08c | 97.63% | -0.46 pts | -2.89 a +1.98 | 9 |
| deportes_previo | optimista | 29 | 26 | 98.18c | 100.00% | +1.82 pts | +1.50 a +2.15 | 0 |
| deportes_previo | conservadora | 27 | 26 | 98.11c | 100.00% | +1.89 pts | +1.54 a +2.24 | 0 |
| otros_cierre | todas | 96 | 28 | 98.88c | 100.00% | +1.12 pts | +0.92 a +1.32 | 0 |
| otros_cierre | optimista | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| otros_cierre | conservadora | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| post_fin_95_97 | todas | 29 | 20 | 96.02c | 100.00% | +3.98 pts | +3.70 a +4.26 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 960 | 328 | 98.53c | 98.85% | +0.32 pts | -0.69 a +1.33 | 11 |
| TOTAL | optimista | 154 | 83 | 98.30c | 98.70% | +0.40 pts | -1.42 a +2.21 | 2 |
| TOTAL | conservadora | 137 | 81 | 98.19c | 98.54% | +0.35 pts | -1.68 a +2.39 | 2 |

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

El periodo sigue abierto (3.0 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.40 pts (IC95 -1.42 a +2.21; n=154, 83 eventos, 2 perdidas)
- Conservadora: +0.35 pts (IC95 -1.68 a +2.39; n=137, 81 eventos, 2 perdidas)
