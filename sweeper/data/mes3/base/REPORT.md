# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 2.5 de 28 | corridas: 68
- Dias efectivos (con datos para ver llenados): 2.5 de 2.5
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 75 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 68 corridas
- Capital inicial: $1,000.00 | valor actual: $1,016.58 | P&L: $+16.58 (+1.66%)
- Efectivo libre: $306.08 | en ordenes abiertas: $605.99 (12) | en posiciones: $101.07 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 84 colocadas, 14 llenadas, 2 que solo se habrian llenado en la lectura optimista, 58 expiradas, 0 sin dato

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
| $50.53 | 96.9c | 99.6c | post_fin_95_97 |  | Will the highest temperature in New York City be between 50°F and 51°F on Decemb |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 788 | sin dato: 0 | abiertas: 473 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 387 | 113 | 99.02c | 99.48% | +0.47 pts | -0.26 a +1.19 | 2 |
| cripto_cierre | optimista | 85 | 39 | 98.53c | 97.65% | -0.88 pts | -4.22 a +2.45 | 2 |
| cripto_cierre | conservadora | 72 | 38 | 98.34c | 97.22% | -1.12 pts | -5.05 a +2.80 | 2 |
| deportes_previo | todas | 329 | 114 | 98.09c | 97.26% | -0.83 pts | -3.64 a +1.98 | 9 |
| deportes_previo | optimista | 27 | 24 | 98.16c | 100.00% | +1.84 pts | +1.53 a +2.15 | 0 |
| deportes_previo | conservadora | 25 | 24 | 98.08c | 100.00% | +1.92 pts | +1.58 a +2.26 | 0 |
| otros_cierre | todas | 53 | 16 | 99.12c | 100.00% | +0.88 pts | +0.62 a +1.13 | 0 |
| otros_cierre | optimista | 5 | 3 | 98.28c | 100.00% | +1.72 pts | +1.22 a +2.22 | 0 |
| otros_cierre | conservadora | 5 | 3 | 98.28c | 100.00% | +1.72 pts | +1.22 a +2.22 | 0 |
| post_fin_95_97 | todas | 19 | 13 | 96.11c | 100.00% | +3.89 pts | +3.52 a +4.26 | 0 |
| post_fin_95_97 | optimista | 6 | 5 | 96.32c | 100.00% | +3.68 pts | +3.27 a +4.09 | 0 |
| post_fin_95_97 | conservadora | 5 | 4 | 96.48c | 100.00% | +3.52 pts | +3.25 a +3.79 | 0 |
| TOTAL | todas | 788 | 255 | 98.57c | 98.60% | +0.03 pts | -1.19 a +1.26 | 11 |
| TOTAL | optimista | 123 | 71 | 98.33c | 98.37% | +0.04 pts | -2.22 a +2.31 | 2 |
| TOTAL | conservadora | 107 | 69 | 98.19c | 98.13% | -0.06 pts | -2.66 a +2.54 | 2 |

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

El periodo sigue abierto (2.5 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.04 pts (IC95 -2.22 a +2.31; n=123, 71 eventos, 2 perdidas)
- Conservadora: -0.06 pts (IC95 -2.66 a +2.54; n=107, 69 eventos, 2 perdidas)
