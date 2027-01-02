# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 6.6 de 28 | corridas: 181
- Dias efectivos (con datos para ver llenados): 6.6 de 6.6
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 302 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 181 corridas
- Capital inicial: $1,000.00 | valor actual: $989.54 | P&L: $-10.46 (-1.05%)
- Efectivo libre: $397.14 | en ordenes abiertas: $548.09 (13) | en posiciones: $44.22 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 206 colocadas, 38 llenadas, 2 que solo se habrian llenado en la lectura optimista, 155 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 99.38c | 100.00% | 56.6-100.0% | +0.62 pts | $+1.56 | 0.16 |
| deportes_previo | 23 | 97.98c | 100.00% | 85.7-100.0% | +2.02 pts | $+22.95 | 0.25 |
| post_fin_95_97 | 9 | 96.19c | 88.70% | 56.5-98.0% | -7.49 pts | $-35.06 | 0.56 |
| TOTAL | 37 | 97.72c | 97.16% | 86.2-99.5% | -0.56 pts | $-10.55 | 0.31 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-51.48 | 96.9c | 0.0 | post_fin_95_97 | Will the highest temperature in New York City be between 48°F and 49°F on December 31? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $44.22 | 97.2c | 97.4c | deportes_previo |  | Wellington Phoenix FC vs. Newcastle United Jets FC: O/U 0.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 4946 | sin dato: 0 | abiertas: 888 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1556 | 525 | 99.11c | 99.29% | +0.18 pts | -0.29 a +0.65 | 11 |
| cripto_cierre | optimista | 290 | 117 | 98.63c | 96.21% | -2.42 pts | -4.97 a +0.13 | 11 |
| cripto_cierre | conservadora | 251 | 110 | 98.52c | 95.62% | -2.91 pts | -5.85 a +0.04 | 11 |
| deportes_previo | todas | 1499 | 511 | 98.19c | 98.26% | +0.07 pts | -0.79 a +0.93 | 27 |
| deportes_previo | optimista | 65 | 57 | 98.15c | 98.46% | +0.31 pts | -2.71 a +3.33 | 1 |
| deportes_previo | conservadora | 61 | 55 | 98.09c | 98.36% | +0.27 pts | -2.95 a +3.49 | 1 |
| otros_cierre | todas | 1836 | 701 | 99.06c | 99.62% | +0.56 pts | +0.25 a +0.88 | 7 |
| otros_cierre | optimista | 112 | 78 | 98.88c | 94.64% | -4.24 pts | -8.88 a +0.40 | 6 |
| otros_cierre | conservadora | 91 | 65 | 98.71c | 93.41% | -5.30 pts | -10.94 a +0.34 | 6 |
| post_fin_95_97 | todas | 55 | 38 | 95.96c | 98.18% | +2.22 pts | -1.34 a +5.78 | 1 |
| post_fin_95_97 | optimista | 15 | 14 | 96.12c | 93.33% | -2.79 pts | -16.05 a +10.48 | 1 |
| post_fin_95_97 | conservadora | 14 | 13 | 96.16c | 92.86% | -3.31 pts | -17.53 a +10.92 | 1 |
| TOTAL | todas | 4946 | 1771 | 98.78c | 99.09% | +0.31 pts | -0.01 a +0.64 | 46 |
| TOTAL | optimista | 482 | 265 | 98.55c | 96.06% | -2.49 pts | -4.45 a -0.52 | 19 |
| TOTAL | conservadora | 417 | 242 | 98.42c | 95.44% | -2.98 pts | -5.25 a -0.71 | 19 |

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

El periodo sigue abierto (6.6 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.49 pts (IC95 -4.45 a -0.52; n=482, 265 eventos, 19 perdidas)
- Conservadora: -2.98 pts (IC95 -5.25 a -0.71; n=417, 242 eventos, 19 perdidas)
