# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 6.3 de 28 | corridas: 173
- Dias efectivos (con datos para ver llenados): 6.3 de 6.3
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 275 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 173 corridas
- Capital inicial: $1,000.00 | valor actual: $986.87 | P&L: $-13.13 (-1.31%)
- Efectivo libre: $394.84 | en ordenes abiertas: $592.04 (13) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 198 colocadas, 35 llenadas, 2 que solo se habrian llenado en la lectura optimista, 150 expiradas, 0 sin dato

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

- Resueltas: 4791 | sin dato: 0 | abiertas: 922 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1528 | 506 | 99.12c | 99.28% | +0.16 pts | -0.32 a +0.64 | 11 |
| cripto_cierre | optimista | 283 | 113 | 98.65c | 96.11% | -2.54 pts | -5.15 a +0.07 | 11 |
| cripto_cierre | conservadora | 244 | 106 | 98.54c | 95.49% | -3.05 pts | -6.08 a -0.02 | 11 |
| deportes_previo | todas | 1460 | 497 | 98.20c | 98.35% | +0.15 pts | -0.72 a +1.02 | 25 |
| deportes_previo | optimista | 65 | 57 | 98.15c | 98.46% | +0.31 pts | -2.71 a +3.33 | 1 |
| deportes_previo | conservadora | 61 | 55 | 98.09c | 98.36% | +0.27 pts | -2.95 a +3.49 | 1 |
| otros_cierre | todas | 1748 | 686 | 99.05c | 99.66% | +0.60 pts | +0.29 a +0.92 | 6 |
| otros_cierre | optimista | 109 | 76 | 98.91c | 95.41% | -3.50 pts | -7.96 a +0.96 | 5 |
| otros_cierre | conservadora | 88 | 63 | 98.74c | 94.32% | -4.42 pts | -9.88 a +1.04 | 5 |
| post_fin_95_97 | todas | 55 | 38 | 95.96c | 98.18% | +2.22 pts | -1.34 a +5.78 | 1 |
| post_fin_95_97 | optimista | 15 | 14 | 96.12c | 93.33% | -2.79 pts | -16.05 a +10.48 | 1 |
| post_fin_95_97 | conservadora | 14 | 13 | 96.16c | 92.86% | -3.31 pts | -17.53 a +10.92 | 1 |
| TOTAL | todas | 4791 | 1723 | 98.78c | 99.12% | +0.34 pts | +0.01 a +0.67 | 43 |
| TOTAL | optimista | 472 | 259 | 98.56c | 96.19% | -2.38 pts | -4.34 a -0.41 | 18 |
| TOTAL | conservadora | 407 | 236 | 98.44c | 95.58% | -2.86 pts | -5.13 a -0.59 | 18 |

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

El periodo sigue abierto (6.3 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.38 pts (IC95 -4.34 a -0.41; n=472, 259 eventos, 18 perdidas)
- Conservadora: -2.86 pts (IC95 -5.13 a -0.59; n=407, 236 eventos, 18 perdidas)
