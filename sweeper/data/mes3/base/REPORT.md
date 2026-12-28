# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 1.8 de 28 | corridas: 52
- Dias efectivos (con datos para ver llenados): 1.8 de 1.8
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 56 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 52 corridas
- Capital inicial: $1,000.00 | valor actual: $1,006.61 | P&L: $+6.61 (+0.66%)
- Efectivo libre: $403.17 | en ordenes abiertas: $452.92 (9) | en posiciones: $150.96 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 64 colocadas, 9 llenadas, 2 que solo se habrian llenado en la lectura optimista, 46 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 3 | 98.23c | 100.00% | 43.8-100.0% | +1.77 pts | $+2.71 | 0.21 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 6 | 97.72c | 100.00% | 61.0-100.0% | +2.28 pts | $+7.05 | 0.31 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.32 | 97.5c | 96.7c | deportes_previo |  | Sydney FC vs. Macarthur FC: O/U 6.5 |
| $50.32 | 97.3c | 97.2c | deportes_previo |  | Spread: Macarthur FC (-2.5) |
| $50.32 | 98.2c | 98.3c | deportes_previo |  | Spread: Arema FC (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 569 | sin dato: 0 | abiertas: 333 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 293 | 85 | 99.16c | 99.32% | +0.16 pts | -0.80 a +1.12 | 2 |
| cripto_cierre | optimista | 53 | 23 | 98.72c | 96.23% | -2.49 pts | -7.95 a +2.98 | 2 |
| cripto_cierre | conservadora | 44 | 22 | 98.53c | 95.45% | -3.08 pts | -9.63 a +3.48 | 2 |
| deportes_previo | todas | 238 | 74 | 98.10c | 97.48% | -0.62 pts | -4.08 a +2.83 | 6 |
| deportes_previo | optimista | 19 | 17 | 97.91c | 100.00% | +2.09 pts | +1.69 a +2.48 | 0 |
| deportes_previo | conservadora | 17 | 17 | 97.77c | 100.00% | +2.23 pts | +1.82 a +2.64 | 0 |
| otros_cierre | todas | 20 | 8 | 98.90c | 100.00% | +1.10 pts | +0.76 a +1.44 | 0 |
| post_fin_95_97 | todas | 18 | 12 | 96.07c | 100.00% | +3.93 pts | +3.54 a +4.32 | 0 |
| post_fin_95_97 | optimista | 6 | 5 | 96.32c | 100.00% | +3.68 pts | +3.27 a +4.09 | 0 |
| post_fin_95_97 | conservadora | 5 | 4 | 96.48c | 100.00% | +3.52 pts | +3.25 a +3.79 | 0 |
| TOTAL | todas | 569 | 178 | 98.61c | 98.59% | -0.01 pts | -1.54 a +1.51 | 8 |
| TOTAL | optimista | 78 | 45 | 98.33c | 97.44% | -0.90 pts | -4.49 a +2.69 | 2 |
| TOTAL | conservadora | 66 | 43 | 98.18c | 96.97% | -1.21 pts | -5.45 a +3.03 | 2 |

Peores casos del registro sombra:

- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Spurs (-31.5)
- 97.4c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET
- 97.3c -> pago 0.0 | deportes_previo | Spread: CD Santa Clara (-3.5)
- 97.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-8.5)

## Veredicto

El periodo sigue abierto (1.8 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.90 pts (IC95 -4.49 a +2.69; n=78, 45 eventos, 2 perdidas)
- Conservadora: -1.21 pts (IC95 -5.45 a +3.03; n=66, 43 eventos, 2 perdidas)
