# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 5.7 de 28 | corridas: 157
- Dias efectivos (con datos para ver llenados): 5.7 de 5.7
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 240 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 157 corridas
- Capital inicial: $1,000.00 | valor actual: $984.55 | P&L: $-15.45 (-1.54%)
- Efectivo libre: $331.54 | en ordenes abiertas: $599.16 (13) | en posiciones: $51.48 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 176 colocadas, 31 llenadas, 2 que solo se habrian llenado en la lectura optimista, 132 expiradas, 0 sin dato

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

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 3364 | sin dato: 0 | abiertas: 1829 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1164 | 337 | 99.07c | 99.05% | -0.01 pts | -0.64 a +0.62 | 11 |
| cripto_cierre | optimista | 259 | 100 | 98.63c | 95.75% | -2.88 pts | -5.73 a -0.02 | 11 |
| cripto_cierre | conservadora | 227 | 97 | 98.52c | 95.15% | -3.36 pts | -6.62 a -0.10 | 11 |
| deportes_previo | todas | 1190 | 436 | 98.13c | 98.15% | +0.02 pts | -0.99 a +1.04 | 22 |
| deportes_previo | optimista | 59 | 52 | 98.14c | 98.31% | +0.16 pts | -3.16 a +3.49 | 1 |
| deportes_previo | conservadora | 55 | 50 | 98.07c | 98.18% | +0.11 pts | -3.46 a +3.68 | 1 |
| otros_cierre | todas | 963 | 253 | 98.88c | 99.48% | +0.61 pts | +0.07 a +1.14 | 5 |
| otros_cierre | optimista | 59 | 38 | 98.72c | 91.53% | -7.20 pts | -15.14 a +0.75 | 5 |
| otros_cierre | conservadora | 53 | 34 | 98.63c | 90.57% | -8.06 pts | -16.82 a +0.70 | 5 |
| post_fin_95_97 | todas | 47 | 33 | 95.98c | 97.87% | +1.89 pts | -2.26 a +6.05 | 1 |
| post_fin_95_97 | optimista | 14 | 13 | 96.18c | 92.86% | -3.32 pts | -17.54 a +10.90 | 1 |
| post_fin_95_97 | conservadora | 13 | 12 | 96.23c | 92.31% | -3.92 pts | -19.25 a +11.41 | 1 |
| TOTAL | todas | 3364 | 1055 | 98.64c | 98.84% | +0.20 pts | -0.25 a +0.65 | 39 |
| TOTAL | optimista | 391 | 202 | 98.48c | 95.40% | -3.09 pts | -5.45 a -0.72 | 18 |
| TOTAL | conservadora | 348 | 192 | 98.38c | 94.83% | -3.55 pts | -6.21 a -0.89 | 18 |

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

El periodo sigue abierto (5.7 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -3.09 pts (IC95 -5.45 a -0.72; n=391, 202 eventos, 18 perdidas)
- Conservadora: -3.55 pts (IC95 -6.21 a -0.89; n=348, 192 eventos, 18 perdidas)
