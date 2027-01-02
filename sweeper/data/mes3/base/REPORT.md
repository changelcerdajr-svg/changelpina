# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 7.0 de 28 | corridas: 190
- Dias efectivos (con datos para ver llenados): 7.0 de 7.0
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 348 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 190 corridas
- Capital inicial: $1,000.00 | valor actual: $989.18 | P&L: $-10.82 (-1.08%)
- Efectivo libre: $397.22 | en ordenes abiertas: $549.16 (12) | en posiciones: $44.46 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 218 colocadas, 40 llenadas, 2 que solo se habrian llenado en la lectura optimista, 166 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 99.38c | 100.00% | 56.6-100.0% | +0.62 pts | $+1.56 | 0.16 |
| deportes_previo | 25 | 97.95c | 100.00% | 86.7-100.0% | +2.05 pts | $+24.34 | 0.26 |
| post_fin_95_97 | 9 | 96.19c | 88.70% | 56.5-98.0% | -7.49 pts | $-35.06 | 0.56 |
| TOTAL | 39 | 97.71c | 97.24% | 86.8-99.5% | -0.47 pts | $-9.16 | 0.31 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-51.48 | 96.9c | 0.0 | post_fin_95_97 | Will the highest temperature in New York City be between 48°F and 49°F on December 31? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $44.46 | 97.6c | 94.0c | deportes_previo |  | Cagliari Calcio vs. Genoa CFC: O/U 5.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 5158 | sin dato: 0 | abiertas: 923 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1632 | 551 | 99.11c | 99.26% | +0.16 pts | -0.31 a +0.62 | 12 |
| cripto_cierre | optimista | 314 | 127 | 98.62c | 96.18% | -2.45 pts | -4.84 a -0.05 | 12 |
| cripto_cierre | conservadora | 273 | 120 | 98.53c | 95.60% | -2.92 pts | -5.68 a -0.17 | 12 |
| deportes_previo | todas | 1520 | 515 | 98.19c | 98.29% | +0.10 pts | -0.75 a +0.95 | 27 |
| deportes_previo | optimista | 67 | 59 | 98.14c | 98.51% | +0.37 pts | -2.56 a +3.30 | 1 |
| deportes_previo | conservadora | 63 | 57 | 98.08c | 98.41% | +0.33 pts | -2.78 a +3.45 | 1 |
| otros_cierre | todas | 1949 | 718 | 99.07c | 99.64% | +0.57 pts | +0.27 a +0.86 | 7 |
| otros_cierre | optimista | 119 | 84 | 98.90c | 94.96% | -3.95 pts | -8.32 a +0.43 | 6 |
| otros_cierre | conservadora | 96 | 69 | 98.72c | 93.75% | -4.97 pts | -10.34 a +0.39 | 6 |
| post_fin_95_97 | todas | 57 | 40 | 95.94c | 98.25% | +2.31 pts | -1.13 a +5.75 | 1 |
| post_fin_95_97 | optimista | 16 | 15 | 96.08c | 93.75% | -2.33 pts | -14.76 a +10.10 | 1 |
| post_fin_95_97 | conservadora | 15 | 14 | 96.12c | 93.33% | -2.79 pts | -16.05 a +10.48 | 1 |
| TOTAL | todas | 5158 | 1820 | 98.79c | 99.11% | +0.32 pts | +0.00 a +0.63 | 47 |
| TOTAL | optimista | 516 | 284 | 98.55c | 96.12% | -2.42 pts | -4.28 a -0.57 | 20 |
| TOTAL | conservadora | 447 | 259 | 98.43c | 95.53% | -2.90 pts | -5.04 a -0.76 | 20 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.9c -> pago 0.0 | otros_cierre | Will Netflix Game Controller be #1 Free App in the US Apple App Store on January 1?
- 98.7c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $50,000 on December 30?
- 98.6c -> pago 0.0 | cripto_cierre | Will the price of Solana be between $50 and $60 on December 31?
- 98.5c -> pago 0.0 | otros_cierre | Will Grok 5 be released by December 31, 2026?
- 98.4c -> pago 0.0 | cripto_cierre | Will the price of Solana be above $60 on December 31?
- 98.3c -> pago 0.0 | deportes_previo | Middlesbrough FC vs. Preston North End FC: O/U 7.5
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.1c -> pago 0.0 | otros_cierre | Will the 5-year Treasury yield hit 5.00% before 2027?

## Veredicto

El periodo sigue abierto (7.0 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.42 pts (IC95 -4.28 a -0.57; n=516, 284 eventos, 20 perdidas)
- Conservadora: -2.90 pts (IC95 -5.04 a -0.76; n=447, 259 eventos, 20 perdidas)
