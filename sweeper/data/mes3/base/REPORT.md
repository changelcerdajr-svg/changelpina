# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 6.1 de 28 | corridas: 167
- Dias efectivos (con datos para ver llenados): 6.1 de 6.1
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 258 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 167 corridas
- Capital inicial: $1,000.00 | valor actual: $986.12 | P&L: $-13.88 (-1.39%)
- Efectivo libre: $398.64 | en ordenes abiertas: $537.74 (12) | en posiciones: $49.23 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 188 colocadas, 35 llenadas, 2 que solo se habrian llenado en la lectura optimista, 141 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 4 | 99.35c | 100.00% | 51.0-100.0% | +0.65 pts | $+1.31 | 0.17 |
| deportes_previo | 22 | 98.00c | 100.00% | 85.1-100.0% | +2.00 pts | $+21.69 | 0.26 |
| post_fin_95_97 | 8 | 96.27c | 87.32% | 52.9-97.8% | -8.95 pts | $-37.39 | 0.61 |
| TOTAL | 34 | 97.74c | 96.91% | 85.1-99.5% | -0.83 pts | $-14.39 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-51.48 | 96.9c | 0.0 | post_fin_95_97 | Will the highest temperature in New York City be between 48°F and 49°F on December 31? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.23 | 97.5c | 98.5c | deportes_previo |  | NEOM SC vs. Al Ahli Saudi Club: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 4505 | sin dato: 0 | abiertas: 1029 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1444 | 486 | 99.12c | 99.24% | +0.12 pts | -0.39 a +0.62 | 11 |
| cripto_cierre | optimista | 267 | 107 | 98.66c | 95.88% | -2.78 pts | -5.55 a -0.02 | 11 |
| cripto_cierre | conservadora | 232 | 101 | 98.54c | 95.26% | -3.28 pts | -6.47 a -0.10 | 11 |
| deportes_previo | todas | 1274 | 465 | 98.18c | 98.27% | +0.09 pts | -0.86 a +1.04 | 23 |
| deportes_previo | optimista | 63 | 55 | 98.19c | 98.41% | +0.23 pts | -2.89 a +3.34 | 1 |
| deportes_previo | conservadora | 59 | 53 | 98.13c | 98.31% | +0.18 pts | -3.15 a +3.50 | 1 |
| otros_cierre | todas | 1733 | 679 | 99.05c | 99.65% | +0.60 pts | +0.29 a +0.92 | 6 |
| otros_cierre | optimista | 108 | 75 | 98.91c | 95.37% | -3.54 pts | -8.03 a +0.96 | 5 |
| otros_cierre | conservadora | 88 | 63 | 98.74c | 94.32% | -4.42 pts | -9.88 a +1.04 | 5 |
| post_fin_95_97 | todas | 54 | 37 | 95.96c | 98.15% | +2.19 pts | -1.44 a +5.82 | 1 |
| post_fin_95_97 | optimista | 15 | 14 | 96.12c | 93.33% | -2.79 pts | -16.05 a +10.48 | 1 |
| post_fin_95_97 | conservadora | 14 | 13 | 96.16c | 92.86% | -3.31 pts | -17.53 a +10.92 | 1 |
| TOTAL | todas | 4505 | 1663 | 98.79c | 99.11% | +0.32 pts | -0.02 a +0.66 | 41 |
| TOTAL | optimista | 453 | 250 | 98.57c | 96.03% | -2.54 pts | -4.58 a -0.50 | 18 |
| TOTAL | conservadora | 393 | 229 | 98.44c | 95.42% | -3.02 pts | -5.37 a -0.67 | 18 |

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

El periodo sigue abierto (6.1 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.54 pts (IC95 -4.58 a -0.50; n=453, 250 eventos, 18 perdidas)
- Conservadora: -3.02 pts (IC95 -5.37 a -0.67; n=393, 229 eventos, 18 perdidas)
