# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 5.9 de 28 | corridas: 162
- Dias efectivos (con datos para ver llenados): 5.9 de 5.9
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 248 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 162 corridas
- Capital inicial: $1,000.00 | valor actual: $985.50 | P&L: $-14.50 (-1.45%)
- Efectivo libre: $398.71 | en ordenes abiertas: $581.55 (12) | en posiciones: $5.25 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 185 colocadas, 34 llenadas, 2 que solo se habrian llenado en la lectura optimista, 139 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 4 | 99.35c | 100.00% | 51.0-100.0% | +0.65 pts | $+1.31 | 0.17 |
| deportes_previo | 21 | 98.00c | 100.00% | 84.5-100.0% | +2.00 pts | $+21.58 | 0.25 |
| post_fin_95_97 | 8 | 96.27c | 87.32% | 52.9-97.8% | -8.95 pts | $-37.39 | 0.61 |
| TOTAL | 33 | 97.74c | 96.90% | 84.7-99.5% | -0.84 pts | $-14.49 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-51.48 | 96.9c | 0.0 | post_fin_95_97 | Will the highest temperature in New York City be between 48°F and 49°F on December 31? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $5.25 | 98.0c | 98.0c | deportes_previo |  | Millwall FC vs. Wolverhampton Wanderers FC: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 4325 | sin dato: 0 | abiertas: 1012 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1418 | 465 | 99.12c | 99.22% | +0.10 pts | -0.41 a +0.62 | 11 |
| cripto_cierre | optimista | 266 | 106 | 98.66c | 95.86% | -2.79 pts | -5.57 a -0.02 | 11 |
| cripto_cierre | conservadora | 231 | 100 | 98.54c | 95.24% | -3.30 pts | -6.50 a -0.10 | 11 |
| deportes_previo | todas | 1253 | 457 | 98.18c | 98.24% | +0.07 pts | -0.90 a +1.03 | 22 |
| deportes_previo | optimista | 63 | 55 | 98.19c | 98.41% | +0.23 pts | -2.89 a +3.34 | 1 |
| deportes_previo | conservadora | 59 | 53 | 98.13c | 98.31% | +0.18 pts | -3.15 a +3.50 | 1 |
| otros_cierre | todas | 1603 | 585 | 99.04c | 99.69% | +0.64 pts | +0.32 a +0.96 | 5 |
| otros_cierre | optimista | 102 | 70 | 98.91c | 95.10% | -3.81 pts | -8.56 a +0.94 | 5 |
| otros_cierre | conservadora | 83 | 59 | 98.74c | 93.98% | -4.77 pts | -10.53 a +1.00 | 5 |
| post_fin_95_97 | todas | 51 | 36 | 95.97c | 98.04% | +2.06 pts | -1.77 a +5.90 | 1 |
| post_fin_95_97 | optimista | 15 | 14 | 96.12c | 93.33% | -2.79 pts | -16.05 a +10.48 | 1 |
| post_fin_95_97 | conservadora | 14 | 13 | 96.16c | 92.86% | -3.31 pts | -17.53 a +10.92 | 1 |
| TOTAL | todas | 4325 | 1539 | 98.78c | 99.10% | +0.32 pts | -0.03 a +0.67 | 39 |
| TOTAL | optimista | 446 | 244 | 98.56c | 95.96% | -2.60 pts | -4.67 a -0.53 | 18 |
| TOTAL | conservadora | 387 | 224 | 98.43c | 95.35% | -3.08 pts | -5.47 a -0.70 | 18 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.7c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $50,000 on December 30?
- 98.6c -> pago 0.0 | cripto_cierre | Will the price of Solana be between $50 and $60 on December 31?
- 98.5c -> pago 0.0 | otros_cierre | Will Grok 5 be released by December 31, 2026?
- 98.4c -> pago 0.0 | cripto_cierre | Will the price of Solana be above $60 on December 31?
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.1c -> pago 0.0 | otros_cierre | Will the 5-year Treasury yield hit 5.00% before 2027?
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.9c -> pago 0.0 | deportes_previo | Central Coast Mariners FC vs. Melbourne City FC: O/U 6.5

## Veredicto

El periodo sigue abierto (5.9 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.60 pts (IC95 -4.67 a -0.53; n=446, 244 eventos, 18 perdidas)
- Conservadora: -3.08 pts (IC95 -5.47 a -0.70; n=387, 224 eventos, 18 perdidas)
