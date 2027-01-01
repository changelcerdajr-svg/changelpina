# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 5.9 de 28 | corridas: 161
- Dias efectivos (con datos para ver llenados): 5.9 de 5.9
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 246 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 161 corridas
- Capital inicial: $1,000.00 | valor actual: $985.11 | P&L: $-14.89 (-1.49%)
- Efectivo libre: $398.45 | en ordenes abiertas: $532.27 (11) | en posiciones: $54.38 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 184 colocadas, 34 llenadas, 2 que solo se habrian llenado en la lectura optimista, 139 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 4 | 99.35c | 100.00% | 51.0-100.0% | +0.65 pts | $+1.31 | 0.17 |
| deportes_previo | 20 | 97.94c | 100.00% | 83.9-100.0% | +2.06 pts | $+21.18 | 0.26 |
| post_fin_95_97 | 8 | 96.27c | 87.32% | 52.9-97.8% | -8.95 pts | $-37.39 | 0.61 |
| TOTAL | 32 | 97.70c | 96.81% | 84.3-99.4% | -0.89 pts | $-14.89 | 0.34 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-51.48 | 96.9c | 0.0 | post_fin_95_97 | Will the highest temperature in New York City be between 48°F and 49°F on December 31? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.13 | 99.2c | 99.2c | deportes_previo |  | Spread: Macarthur FC (-3.5) |
| $5.25 | 98.0c | 98.0c | deportes_previo |  | Millwall FC vs. Wolverhampton Wanderers FC: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 4246 | sin dato: 0 | abiertas: 1072 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1408 | 461 | 99.12c | 99.22% | +0.10 pts | -0.42 a +0.62 | 11 |
| cripto_cierre | optimista | 266 | 106 | 98.66c | 95.86% | -2.79 pts | -5.57 a -0.02 | 11 |
| cripto_cierre | conservadora | 231 | 100 | 98.54c | 95.24% | -3.30 pts | -6.50 a -0.10 | 11 |
| deportes_previo | todas | 1246 | 456 | 98.17c | 98.23% | +0.06 pts | -0.91 a +1.03 | 22 |
| deportes_previo | optimista | 63 | 55 | 98.19c | 98.41% | +0.23 pts | -2.89 a +3.34 | 1 |
| deportes_previo | conservadora | 59 | 53 | 98.13c | 98.31% | +0.18 pts | -3.15 a +3.50 | 1 |
| otros_cierre | todas | 1541 | 546 | 99.04c | 99.68% | +0.63 pts | +0.30 a +0.97 | 5 |
| otros_cierre | optimista | 95 | 64 | 98.93c | 94.74% | -4.19 pts | -9.28 a +0.89 | 5 |
| otros_cierre | conservadora | 77 | 54 | 98.76c | 93.51% | -5.26 pts | -11.44 a +0.93 | 5 |
| post_fin_95_97 | todas | 51 | 36 | 95.97c | 98.04% | +2.06 pts | -1.77 a +5.90 | 1 |
| post_fin_95_97 | optimista | 15 | 14 | 96.12c | 93.33% | -2.79 pts | -16.05 a +10.48 | 1 |
| post_fin_95_97 | conservadora | 14 | 13 | 96.16c | 92.86% | -3.31 pts | -17.53 a +10.92 | 1 |
| TOTAL | todas | 4246 | 1495 | 98.78c | 99.08% | +0.31 pts | -0.05 a +0.66 | 39 |
| TOTAL | optimista | 439 | 238 | 98.56c | 95.90% | -2.66 pts | -4.77 a -0.56 | 18 |
| TOTAL | conservadora | 381 | 219 | 98.43c | 95.28% | -3.16 pts | -5.58 a -0.73 | 18 |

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

- Optimista: -2.66 pts (IC95 -4.77 a -0.56; n=439, 238 eventos, 18 perdidas)
- Conservadora: -3.16 pts (IC95 -5.58 a -0.73; n=381, 219 eventos, 18 perdidas)
