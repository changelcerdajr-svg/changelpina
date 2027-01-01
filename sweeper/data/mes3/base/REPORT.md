# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 6.0 de 28 | corridas: 164
- Dias efectivos (con datos para ver llenados): 6.0 de 6.0
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 253 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 164 corridas
- Capital inicial: $1,000.00 | valor actual: $985.31 | P&L: $-14.69 (-1.47%)
- Efectivo libre: $398.71 | en ordenes abiertas: $532.32 (11) | en posiciones: $54.48 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 185 colocadas, 35 llenadas, 2 que solo se habrian llenado en la lectura optimista, 139 expiradas, 0 sin dato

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
| $5.25 | 98.0c | 94.3c | deportes_previo |  | Millwall FC vs. Wolverhampton Wanderers FC: O/U 6.5 |
| $49.23 | 97.5c | 97.5c | deportes_previo |  | NEOM SC vs. Al Ahli Saudi Club: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 4440 | sin dato: 0 | abiertas: 953 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1438 | 480 | 99.12c | 99.24% | +0.11 pts | -0.39 a +0.62 | 11 |
| cripto_cierre | optimista | 266 | 106 | 98.66c | 95.86% | -2.79 pts | -5.57 a -0.02 | 11 |
| cripto_cierre | conservadora | 231 | 100 | 98.54c | 95.24% | -3.30 pts | -6.50 a -0.10 | 11 |
| deportes_previo | todas | 1256 | 460 | 98.18c | 98.25% | +0.07 pts | -0.89 a +1.03 | 22 |
| deportes_previo | optimista | 63 | 55 | 98.19c | 98.41% | +0.23 pts | -2.89 a +3.34 | 1 |
| deportes_previo | conservadora | 59 | 53 | 98.13c | 98.31% | +0.18 pts | -3.15 a +3.50 | 1 |
| otros_cierre | todas | 1692 | 651 | 99.05c | 99.70% | +0.66 pts | +0.35 a +0.96 | 5 |
| otros_cierre | optimista | 106 | 73 | 98.91c | 95.28% | -3.63 pts | -8.21 a +0.95 | 5 |
| otros_cierre | conservadora | 87 | 62 | 98.76c | 94.25% | -4.50 pts | -10.02 a +1.01 | 5 |
| post_fin_95_97 | todas | 54 | 37 | 95.96c | 98.15% | +2.19 pts | -1.44 a +5.82 | 1 |
| post_fin_95_97 | optimista | 15 | 14 | 96.12c | 93.33% | -2.79 pts | -16.05 a +10.48 | 1 |
| post_fin_95_97 | conservadora | 14 | 13 | 96.16c | 92.86% | -3.31 pts | -17.53 a +10.92 | 1 |
| TOTAL | todas | 4440 | 1624 | 98.79c | 99.12% | +0.33 pts | -0.01 a +0.68 | 39 |
| TOTAL | optimista | 450 | 247 | 98.57c | 96.00% | -2.57 pts | -4.62 a -0.51 | 18 |
| TOTAL | conservadora | 391 | 227 | 98.44c | 95.40% | -3.04 pts | -5.41 a -0.68 | 18 |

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

El periodo sigue abierto (6.0 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.57 pts (IC95 -4.62 a -0.51; n=450, 247 eventos, 18 perdidas)
- Conservadora: -3.04 pts (IC95 -5.41 a -0.68; n=391, 227 eventos, 18 perdidas)
