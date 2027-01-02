# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 6.5 de 28 | corridas: 178
- Dias efectivos (con datos para ver llenados): 6.5 de 6.5
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 292 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 178 corridas
- Capital inicial: $1,000.00 | valor actual: $987.11 | P&L: $-12.89 (-1.29%)
- Efectivo libre: $394.70 | en ordenes abiertas: $449.25 (11) | en posiciones: $142.93 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 204 colocadas, 38 llenadas, 2 que solo se habrian llenado en la lectura optimista, 155 expiradas, 0 sin dato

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

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.36 | 95.5c | 95.5c | post_fin_95_97 |  | Spread: Georgia (-24.5) |
| $49.35 | 99.5c | 99.8c | cripto_cierre |  | XRP Up or Down - January 1, 4:00PM-8:00PM ET |
| $44.22 | 97.2c | 97.4c | deportes_previo |  | Wellington Phoenix FC vs. Newcastle United Jets FC: O/U 0.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 4882 | sin dato: 0 | abiertas: 881 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1546 | 520 | 99.12c | 99.29% | +0.17 pts | -0.30 a +0.65 | 11 |
| cripto_cierre | optimista | 287 | 115 | 98.64c | 96.17% | -2.47 pts | -5.05 a +0.11 | 11 |
| cripto_cierre | conservadora | 248 | 108 | 98.53c | 95.56% | -2.97 pts | -5.95 a +0.02 | 11 |
| deportes_previo | todas | 1482 | 506 | 98.20c | 98.31% | +0.11 pts | -0.75 a +0.97 | 26 |
| deportes_previo | optimista | 65 | 57 | 98.15c | 98.46% | +0.31 pts | -2.71 a +3.33 | 1 |
| deportes_previo | conservadora | 61 | 55 | 98.09c | 98.36% | +0.27 pts | -2.95 a +3.49 | 1 |
| otros_cierre | todas | 1799 | 696 | 99.05c | 99.67% | +0.61 pts | +0.31 a +0.91 | 6 |
| otros_cierre | optimista | 110 | 76 | 98.90c | 95.45% | -3.45 pts | -7.87 a +0.98 | 5 |
| otros_cierre | conservadora | 89 | 63 | 98.72c | 94.38% | -4.34 pts | -9.75 a +1.06 | 5 |
| post_fin_95_97 | todas | 55 | 38 | 95.96c | 98.18% | +2.22 pts | -1.34 a +5.78 | 1 |
| post_fin_95_97 | optimista | 15 | 14 | 96.12c | 93.33% | -2.79 pts | -16.05 a +10.48 | 1 |
| post_fin_95_97 | conservadora | 14 | 13 | 96.16c | 92.86% | -3.31 pts | -17.53 a +10.92 | 1 |
| TOTAL | todas | 4882 | 1756 | 98.78c | 99.12% | +0.34 pts | +0.01 a +0.66 | 44 |
| TOTAL | optimista | 477 | 261 | 98.55c | 96.23% | -2.33 pts | -4.27 a -0.38 | 18 |
| TOTAL | conservadora | 412 | 238 | 98.43c | 95.63% | -2.79 pts | -5.04 a -0.55 | 18 |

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

El periodo sigue abierto (6.5 de 28 dias). Hasta ahora: **Sin ventaja**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -2.33 pts (IC95 -4.27 a -0.38; n=477, 261 eventos, 18 perdidas)
- Conservadora: -2.79 pts (IC95 -5.04 a -0.55; n=412, 238 eventos, 18 perdidas)
