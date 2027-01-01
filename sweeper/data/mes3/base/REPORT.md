# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 5.8 de 28 | corridas: 159
- Dias efectivos (con datos para ver llenados): 5.8 de 5.8
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 242 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 159 corridas
- Capital inicial: $1,000.00 | valor actual: $984.55 | P&L: $-15.45 (-1.54%)
- Efectivo libre: $344.07 | en ordenes abiertas: $532.25 (11) | en posiciones: $105.86 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 183 colocadas, 33 llenadas, 2 que solo se habrian llenado en la lectura optimista, 139 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 3 | 99.40c | 100.00% | 43.8-100.0% | +0.60 pts | $+0.92 | 0.21 |
| deportes_previo | 20 | 97.94c | 100.00% | 83.9-100.0% | +2.06 pts | $+21.18 | 0.26 |
| post_fin_95_97 | 7 | 96.42c | 85.49% | 48.7-97.4% | -10.93 pts | $-39.93 | 0.61 |
| TOTAL | 30 | 97.73c | 96.59% | 83.3-99.4% | -1.14 pts | $-17.83 | 0.34 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-51.48 | 96.9c | 0.0 | post_fin_95_97 | Will the highest temperature in New York City be between 48°F and 49°F on December 31? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.48 | 95.3c | 99.7c | post_fin_95_97 |  | Will the highest temperature in Seattle be between 50°F and 51°F on December 31? |
| $49.13 | 99.2c | 99.2c | deportes_previo |  | Spread: Macarthur FC (-3.5) |
| $5.25 | 98.0c | 98.0c | deportes_previo |  | Millwall FC vs. Wolverhampton Wanderers FC: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 4067 | sin dato: 0 | abiertas: 1170 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1378 | 445 | 99.11c | 99.20% | +0.09 pts | -0.44 a +0.62 | 11 |
| cripto_cierre | optimista | 265 | 106 | 98.65c | 95.85% | -2.81 pts | -5.59 a -0.02 | 11 |
| cripto_cierre | conservadora | 230 | 100 | 98.53c | 95.22% | -3.32 pts | -6.53 a -0.10 | 11 |
| deportes_previo | todas | 1227 | 447 | 98.15c | 98.21% | +0.05 pts | -0.93 a +1.04 | 22 |
| deportes_previo | optimista | 62 | 54 | 98.17c | 98.39% | +0.22 pts | -2.95 a +3.39 | 1 |
| deportes_previo | conservadora | 58 | 52 | 98.11c | 98.28% | +0.17 pts | -3.21 a +3.56 | 1 |
| otros_cierre | todas | 1414 | 457 | 99.02c | 99.65% | +0.63 pts | +0.27 a +0.99 | 5 |
| otros_cierre | optimista | 87 | 58 | 98.88c | 94.25% | -4.63 pts | -10.16 a +0.91 | 5 |
| otros_cierre | conservadora | 73 | 50 | 98.73c | 93.15% | -5.58 pts | -12.09 a +0.93 | 5 |
| post_fin_95_97 | todas | 48 | 34 | 96.00c | 97.92% | +1.92 pts | -2.15 a +5.99 | 1 |
| post_fin_95_97 | optimista | 14 | 13 | 96.18c | 92.86% | -3.32 pts | -17.54 a +10.90 | 1 |
| post_fin_95_97 | conservadora | 13 | 12 | 96.23c | 92.31% | -3.92 pts | -19.25 a +11.41 | 1 |
| TOTAL | todas | 4067 | 1379 | 98.75c | 99.04% | +0.29 pts | -0.09 a +0.66 | 39 |
| TOTAL | optimista | 428 | 230 | 98.55c | 95.79% | -2.75 pts | -4.92 a -0.59 | 18 |
| TOTAL | conservadora | 374 | 213 | 98.43c | 95.19% | -3.24 pts | -5.71 a -0.77 | 18 |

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

El periodo sigue abierto (5.8 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.75 pts (IC95 -4.92 a -0.59; n=428, 230 eventos, 18 perdidas)
- Conservadora: -3.24 pts (IC95 -5.71 a -0.77; n=374, 213 eventos, 18 perdidas)
