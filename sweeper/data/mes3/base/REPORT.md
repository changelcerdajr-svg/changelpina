# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 5.6 de 28 | corridas: 154
- Dias efectivos (con datos para ver llenados): 5.6 de 5.6
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 234 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 154 corridas
- Capital inicial: $1,000.00 | valor actual: $982.37 | P&L: $-17.63 (-1.76%)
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
| $44.10 | 98.4c | 98.5c | deportes_previo |  | Spread: Adelaide United FC (-3.5) |
| $48.98 | 97.4c | 97.0c | deportes_previo |  | Spread: Auckland FC (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 2743 | sin dato: 0 | abiertas: 2350 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 851 | 265 | 98.95c | 98.71% | -0.24 pts | -1.09 a +0.61 | 11 |
| cripto_cierre | optimista | 207 | 84 | 98.54c | 94.69% | -3.86 pts | -7.39 a -0.32 | 11 |
| cripto_cierre | conservadora | 184 | 83 | 98.44c | 94.02% | -4.42 pts | -8.40 a -0.44 | 11 |
| deportes_previo | todas | 1120 | 417 | 98.08c | 98.04% | -0.04 pts | -1.12 a +1.04 | 22 |
| deportes_previo | optimista | 55 | 48 | 98.09c | 98.18% | +0.10 pts | -3.48 a +3.67 | 1 |
| deportes_previo | conservadora | 51 | 46 | 98.01c | 98.04% | +0.03 pts | -3.82 a +3.88 | 1 |
| otros_cierre | todas | 730 | 208 | 98.84c | 99.32% | +0.47 pts | -0.22 a +1.17 | 5 |
| otros_cierre | optimista | 51 | 32 | 98.70c | 90.20% | -8.50 pts | -17.58 a +0.58 | 5 |
| otros_cierre | conservadora | 45 | 28 | 98.58c | 88.89% | -9.69 pts | -19.86 a +0.47 | 5 |
| post_fin_95_97 | todas | 42 | 30 | 96.00c | 100.00% | +4.00 pts | +3.76 a +4.24 | 0 |
| post_fin_95_97 | optimista | 12 | 11 | 96.10c | 100.00% | +3.90 pts | +3.48 a +4.32 | 0 |
| post_fin_95_97 | conservadora | 11 | 10 | 96.15c | 100.00% | +3.85 pts | +3.41 a +4.28 | 0 |
| TOTAL | todas | 2743 | 917 | 98.52c | 98.61% | +0.10 pts | -0.45 a +0.64 | 38 |
| TOTAL | optimista | 325 | 174 | 98.40c | 94.77% | -3.63 pts | -6.39 a -0.87 | 17 |
| TOTAL | conservadora | 291 | 166 | 98.30c | 94.16% | -4.14 pts | -7.22 a -1.07 | 17 |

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

El periodo sigue abierto (5.6 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -3.63 pts (IC95 -6.39 a -0.87; n=325, 174 eventos, 17 perdidas)
- Conservadora: -4.14 pts (IC95 -7.22 a -1.07; n=291, 166 eventos, 17 perdidas)
