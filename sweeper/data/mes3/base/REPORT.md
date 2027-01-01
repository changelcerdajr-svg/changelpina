# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 5.8 de 28 | corridas: 158
- Dias efectivos (con datos para ver llenados): 5.8 de 5.8
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 241 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 158 corridas
- Capital inicial: $1,000.00 | valor actual: $984.55 | P&L: $-15.45 (-1.54%)
- Efectivo libre: $331.54 | en ordenes abiertas: $544.78 (11) | en posiciones: $105.86 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 177 colocadas, 33 llenadas, 2 que solo se habrian llenado en la lectura optimista, 133 expiradas, 0 sin dato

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

- Resueltas: 3973 | sin dato: 0 | abiertas: 1241 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1351 | 421 | 99.11c | 99.19% | +0.07 pts | -0.47 a +0.61 | 11 |
| cripto_cierre | optimista | 263 | 104 | 98.65c | 95.82% | -2.83 pts | -5.64 a -0.02 | 11 |
| cripto_cierre | conservadora | 229 | 99 | 98.53c | 95.20% | -3.33 pts | -6.56 a -0.10 | 11 |
| deportes_previo | todas | 1221 | 445 | 98.15c | 98.20% | +0.05 pts | -0.94 a +1.04 | 22 |
| deportes_previo | optimista | 61 | 53 | 98.14c | 98.36% | +0.22 pts | -3.00 a +3.44 | 1 |
| deportes_previo | conservadora | 57 | 51 | 98.08c | 98.25% | +0.17 pts | -3.28 a +3.61 | 1 |
| otros_cierre | todas | 1353 | 426 | 99.01c | 99.63% | +0.62 pts | +0.24 a +1.00 | 5 |
| otros_cierre | optimista | 81 | 55 | 98.89c | 93.83% | -5.06 pts | -10.97 a +0.85 | 5 |
| otros_cierre | conservadora | 67 | 47 | 98.73c | 92.54% | -6.19 pts | -13.22 a +0.83 | 5 |
| post_fin_95_97 | todas | 48 | 34 | 96.00c | 97.92% | +1.92 pts | -2.15 a +5.99 | 1 |
| post_fin_95_97 | optimista | 14 | 13 | 96.18c | 92.86% | -3.32 pts | -17.54 a +10.90 | 1 |
| post_fin_95_97 | conservadora | 13 | 12 | 96.23c | 92.31% | -3.92 pts | -19.25 a +11.41 | 1 |
| TOTAL | todas | 3973 | 1322 | 98.75c | 99.02% | +0.27 pts | -0.11 a +0.65 | 39 |
| TOTAL | optimista | 419 | 224 | 98.54c | 95.70% | -2.83 pts | -5.04 a -0.63 | 18 |
| TOTAL | conservadora | 366 | 208 | 98.41c | 95.08% | -3.33 pts | -5.86 a -0.81 | 18 |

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

- Optimista: -2.83 pts (IC95 -5.04 a -0.63; n=419, 224 eventos, 18 perdidas)
- Conservadora: -3.33 pts (IC95 -5.86 a -0.81; n=366, 208 eventos, 18 perdidas)
