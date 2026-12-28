# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 2.4 de 28 | corridas: 66
- Dias efectivos (con datos para ver llenados): 2.4 de 2.4
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 71 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 66 corridas
- Capital inicial: $1,000.00 | valor actual: $1,016.45 | P&L: $+16.45 (+1.65%)
- Efectivo libre: $205.57 | en ordenes abiertas: $706.49 (14) | en posiciones: $101.07 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 83 colocadas, 14 llenadas, 2 que solo se habrian llenado en la lectura optimista, 55 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 9 | 98.10c | 100.00% | 70.1-100.0% | +1.90 pts | $+8.79 | 0.21 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 12 | 97.88c | 100.00% | 75.7-100.0% | +2.12 pts | $+13.13 | 0.26 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.53 | 95.1c | 99.0c | post_fin_95_97 |  | Will the highest temperature in Seattle be 58°F or higher on December 28? |
| $50.53 | 96.9c | 99.4c | post_fin_95_97 |  | Will the highest temperature in New York City be between 50°F and 51°F on Decemb |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 763 | sin dato: 0 | abiertas: 479 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 382 | 110 | 99.04c | 99.48% | +0.44 pts | -0.30 a +1.17 | 2 |
| cripto_cierre | optimista | 80 | 36 | 98.61c | 97.50% | -1.11 pts | -4.66 a +2.44 | 2 |
| cripto_cierre | conservadora | 67 | 35 | 98.43c | 97.01% | -1.41 pts | -5.64 a +2.81 | 2 |
| deportes_previo | todas | 319 | 108 | 98.08c | 97.18% | -0.90 pts | -3.80 a +1.99 | 9 |
| deportes_previo | optimista | 26 | 23 | 98.13c | 100.00% | +1.87 pts | +1.55 a +2.19 | 0 |
| deportes_previo | conservadora | 24 | 23 | 98.05c | 100.00% | +1.95 pts | +1.61 a +2.30 | 0 |
| otros_cierre | todas | 43 | 14 | 99.16c | 100.00% | +0.84 pts | +0.54 a +1.14 | 0 |
| otros_cierre | optimista | 1 | 1 | 98.30c | 100.00% | +1.70 pts | - | 0 |
| otros_cierre | conservadora | 1 | 1 | 98.30c | 100.00% | +1.70 pts | - | 0 |
| post_fin_95_97 | todas | 19 | 13 | 96.11c | 100.00% | +3.89 pts | +3.52 a +4.26 | 0 |
| post_fin_95_97 | optimista | 6 | 5 | 96.32c | 100.00% | +3.68 pts | +3.27 a +4.09 | 0 |
| post_fin_95_97 | conservadora | 5 | 4 | 96.48c | 100.00% | +3.52 pts | +3.25 a +3.79 | 0 |
| TOTAL | todas | 763 | 244 | 98.57c | 98.56% | -0.02 pts | -1.28 a +1.25 | 11 |
| TOTAL | optimista | 113 | 65 | 98.38c | 98.23% | -0.15 pts | -2.61 a +2.32 | 2 |
| TOTAL | conservadora | 97 | 63 | 98.23c | 97.94% | -0.29 pts | -3.16 a +2.57 | 2 |

Peores casos del registro sombra:

- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.8c -> pago 0.0 | deportes_previo | Spread: Kidderminster Harriers FC (-3.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Spurs (-31.5)
- 97.4c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET
- 97.4c -> pago 0.0 | deportes_previo | Tamworth FC vs. Kidderminster Harriers FC: O/U 6.5
- 97.3c -> pago 0.0 | deportes_previo | Spread: CD Santa Clara (-3.5)
- 97.1c -> pago 0.0 | deportes_previo | Hampton & Richmond Borough vs. Hemel Hempstead Town: O/U 6.5

## Veredicto

El periodo sigue abierto (2.4 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.15 pts (IC95 -2.61 a +2.32; n=113, 65 eventos, 2 perdidas)
- Conservadora: -0.29 pts (IC95 -3.16 a +2.57; n=97, 63 eventos, 2 perdidas)
