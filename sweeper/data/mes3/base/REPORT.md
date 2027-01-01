# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 5.7 de 28 | corridas: 156
- Dias efectivos (con datos para ver llenados): 5.7 de 5.7
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 238 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 156 corridas
- Capital inicial: $1,000.00 | valor actual: $982.59 | P&L: $-17.41 (-1.74%)
- Efectivo libre: $321.46 | en ordenes abiertas: $514.13 (11) | en posiciones: $196.04 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 172 colocadas, 31 llenadas, 2 que solo se habrian llenado en la lectura optimista, 130 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 3 | 99.40c | 100.00% | 43.8-100.0% | +0.60 pts | $+0.92 | 0.21 |
| deportes_previo | 18 | 97.95c | 100.00% | 82.4-100.0% | +2.05 pts | $+19.16 | 0.26 |
| post_fin_95_97 | 6 | 96.33c | 100.00% | 61.0-100.0% | +3.67 pts | $+11.55 | 0.62 |
| TOTAL | 27 | 97.75c | 100.00% | 87.5-100.0% | +2.25 pts | $+31.62 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.48 | 95.3c | 99.7c | post_fin_95_97 |  | Will the highest temperature in Seattle be between 50°F and 51°F on December 31? |
| $51.48 | 96.9c | 0.1c | post_fin_95_97 |  | Will the highest temperature in New York City be between 48°F and 49°F on Decemb |
| $44.10 | 98.4c | 99.0c | deportes_previo |  | Spread: Adelaide United FC (-3.5) |
| $48.98 | 97.4c | 97.0c | deportes_previo |  | Spread: Auckland FC (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 3040 | sin dato: 0 | abiertas: 2130 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 975 | 282 | 98.97c | 98.87% | -0.10 pts | -0.85 a +0.65 | 11 |
| cripto_cierre | optimista | 247 | 94 | 98.60c | 95.55% | -3.05 pts | -6.05 a -0.06 | 11 |
| cripto_cierre | conservadora | 218 | 92 | 98.49c | 94.95% | -3.54 pts | -6.93 a -0.15 | 11 |
| deportes_previo | todas | 1137 | 423 | 98.08c | 98.07% | -0.01 pts | -1.07 a +1.05 | 22 |
| deportes_previo | optimista | 56 | 49 | 98.09c | 98.21% | +0.12 pts | -3.39 a +3.63 | 1 |
| deportes_previo | conservadora | 52 | 47 | 98.02c | 98.08% | +0.06 pts | -3.72 a +3.84 | 1 |
| otros_cierre | todas | 884 | 216 | 98.86c | 99.43% | +0.58 pts | -0.00 a +1.15 | 5 |
| otros_cierre | optimista | 53 | 33 | 98.68c | 90.57% | -8.11 pts | -16.90 a +0.68 | 5 |
| otros_cierre | conservadora | 47 | 29 | 98.56c | 89.36% | -9.20 pts | -19.00 a +0.60 | 5 |
| post_fin_95_97 | todas | 44 | 31 | 95.99c | 100.00% | +4.01 pts | +3.78 a +4.24 | 0 |
| post_fin_95_97 | optimista | 13 | 12 | 96.12c | 100.00% | +3.88 pts | +3.49 a +4.26 | 0 |
| post_fin_95_97 | conservadora | 12 | 11 | 96.18c | 100.00% | +3.83 pts | +3.43 a +4.22 | 0 |
| TOTAL | todas | 3040 | 949 | 98.56c | 98.75% | +0.19 pts | -0.31 a +0.68 | 38 |
| TOTAL | optimista | 369 | 187 | 98.45c | 95.39% | -3.05 pts | -5.51 a -0.60 | 17 |
| TOTAL | conservadora | 329 | 178 | 98.34c | 94.83% | -3.51 pts | -6.26 a -0.76 | 17 |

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

- Optimista: -3.05 pts (IC95 -5.51 a -0.60; n=369, 187 eventos, 17 perdidas)
- Conservadora: -3.51 pts (IC95 -6.26 a -0.76; n=329, 178 eventos, 17 perdidas)
