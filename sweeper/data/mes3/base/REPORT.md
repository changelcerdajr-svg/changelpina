# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 6.2 de 28 | corridas: 170
- Dias efectivos (con datos para ver llenados): 6.2 de 6.2
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 267 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 170 corridas
- Capital inicial: $1,000.00 | valor actual: $986.87 | P&L: $-13.13 (-1.31%)
- Efectivo libre: $399.64 | en ordenes abiertas: $587.24 (13) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 191 colocadas, 35 llenadas, 2 que solo se habrian llenado en la lectura optimista, 143 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 4 | 99.35c | 100.00% | 51.0-100.0% | +0.65 pts | $+1.31 | 0.17 |
| deportes_previo | 23 | 97.98c | 100.00% | 85.7-100.0% | +2.02 pts | $+22.95 | 0.25 |
| post_fin_95_97 | 8 | 96.27c | 87.32% | 52.9-97.8% | -8.95 pts | $-37.39 | 0.61 |
| TOTAL | 35 | 97.74c | 97.00% | 85.5-99.5% | -0.74 pts | $-13.13 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-51.48 | 96.9c | 0.0 | post_fin_95_97 | Will the highest temperature in New York City be between 48°F and 49°F on December 31? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 4759 | sin dato: 0 | abiertas: 906 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1518 | 496 | 99.12c | 99.28% | +0.16 pts | -0.33 a +0.64 | 11 |
| cripto_cierre | optimista | 282 | 112 | 98.65c | 96.10% | -2.56 pts | -5.18 a +0.07 | 11 |
| cripto_cierre | conservadora | 243 | 105 | 98.55c | 95.47% | -3.08 pts | -6.12 a -0.03 | 11 |
| deportes_previo | todas | 1446 | 494 | 98.20c | 98.34% | +0.13 pts | -0.74 a +1.01 | 25 |
| deportes_previo | optimista | 64 | 56 | 98.17c | 98.44% | +0.27 pts | -2.80 a +3.34 | 1 |
| deportes_previo | conservadora | 60 | 54 | 98.11c | 98.33% | +0.23 pts | -3.05 a +3.50 | 1 |
| otros_cierre | todas | 1740 | 683 | 99.05c | 99.66% | +0.60 pts | +0.29 a +0.92 | 6 |
| otros_cierre | optimista | 108 | 75 | 98.91c | 95.37% | -3.54 pts | -8.03 a +0.96 | 5 |
| otros_cierre | conservadora | 88 | 63 | 98.74c | 94.32% | -4.42 pts | -9.88 a +1.04 | 5 |
| post_fin_95_97 | todas | 55 | 38 | 95.96c | 98.18% | +2.22 pts | -1.34 a +5.78 | 1 |
| post_fin_95_97 | optimista | 15 | 14 | 96.12c | 93.33% | -2.79 pts | -16.05 a +10.48 | 1 |
| post_fin_95_97 | conservadora | 14 | 13 | 96.16c | 92.86% | -3.31 pts | -17.53 a +10.92 | 1 |
| TOTAL | todas | 4759 | 1707 | 98.78c | 99.12% | +0.34 pts | +0.01 a +0.67 | 43 |
| TOTAL | optimista | 469 | 256 | 98.57c | 96.16% | -2.40 pts | -4.38 a -0.43 | 18 |
| TOTAL | conservadora | 405 | 234 | 98.44c | 95.56% | -2.89 pts | -5.17 a -0.60 | 18 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.7c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $50,000 on December 30?
- 98.6c -> pago 0.0 | cripto_cierre | Will the price of Solana be between $50 and $60 on December 31?
- 98.5c -> pago 0.0 | otros_cierre | Will Grok 5 be released by December 31, 2026?
- 98.4c -> pago 0.0 | cripto_cierre | Will the price of Solana be above $60 on December 31?
- 98.3c -> pago 0.0 | deportes_previo | Middlesbrough FC vs. Preston North End FC: O/U 7.5
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.1c -> pago 0.0 | otros_cierre | Will the 5-year Treasury yield hit 5.00% before 2027?
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)

## Veredicto

El periodo sigue abierto (6.2 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.40 pts (IC95 -4.38 a -0.43; n=469, 256 eventos, 18 perdidas)
- Conservadora: -2.89 pts (IC95 -5.17 a -0.60; n=405, 234 eventos, 18 perdidas)
