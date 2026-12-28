# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 2.3 de 28 | corridas: 65
- Dias efectivos (con datos para ver llenados): 2.3 de 2.3
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 70 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 65 corridas
- Capital inicial: $1,000.00 | valor actual: $1,014.80 | P&L: $+14.80 (+1.48%)
- Efectivo libre: $204.23 | en ordenes abiertas: $604.85 (12) | en posiciones: $202.09 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 81 colocadas, 14 llenadas, 2 que solo se habrian llenado en la lectura optimista, 55 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 7 | 98.10c | 100.00% | 64.6-100.0% | +1.90 pts | $+6.83 | 0.22 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 10 | 97.83c | 100.00% | 72.2-100.0% | +2.17 pts | $+11.17 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.53 | 95.1c | 98.9c | post_fin_95_97 |  | Will the highest temperature in Seattle be 58°F or higher on December 28? |
| $50.53 | 96.9c | 97.9c | post_fin_95_97 |  | Will the highest temperature in New York City be between 50°F and 51°F on Decemb |
| $50.49 | 98.7c | 99.1c | deportes_previo |  | St. Thomas (FL) Bobcats vs. Florida Atlantic Owls |
| $50.53 | 97.5c | 99.2c | deportes_previo |  | Spread: FC Arouca (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 753 | sin dato: 0 | abiertas: 474 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 382 | 110 | 99.04c | 99.48% | +0.44 pts | -0.30 a +1.17 | 2 |
| cripto_cierre | optimista | 80 | 36 | 98.61c | 97.50% | -1.11 pts | -4.66 a +2.44 | 2 |
| cripto_cierre | conservadora | 67 | 35 | 98.43c | 97.01% | -1.41 pts | -5.64 a +2.81 | 2 |
| deportes_previo | todas | 311 | 106 | 98.08c | 97.11% | -0.97 pts | -3.94 a +2.00 | 9 |
| deportes_previo | optimista | 25 | 22 | 98.12c | 100.00% | +1.88 pts | +1.55 a +2.22 | 0 |
| deportes_previo | conservadora | 23 | 22 | 98.03c | 100.00% | +1.97 pts | +1.61 a +2.33 | 0 |
| otros_cierre | todas | 41 | 13 | 99.18c | 100.00% | +0.82 pts | +0.51 a +1.13 | 0 |
| otros_cierre | optimista | 1 | 1 | 98.30c | 100.00% | +1.70 pts | - | 0 |
| otros_cierre | conservadora | 1 | 1 | 98.30c | 100.00% | +1.70 pts | - | 0 |
| post_fin_95_97 | todas | 19 | 13 | 96.11c | 100.00% | +3.89 pts | +3.52 a +4.26 | 0 |
| post_fin_95_97 | optimista | 6 | 5 | 96.32c | 100.00% | +3.68 pts | +3.27 a +4.09 | 0 |
| post_fin_95_97 | conservadora | 5 | 4 | 96.48c | 100.00% | +3.52 pts | +3.25 a +3.79 | 0 |
| TOTAL | todas | 753 | 241 | 98.58c | 98.54% | -0.04 pts | -1.32 a +1.25 | 11 |
| TOTAL | optimista | 112 | 64 | 98.38c | 98.21% | -0.16 pts | -2.65 a +2.33 | 2 |
| TOTAL | conservadora | 96 | 62 | 98.23c | 97.92% | -0.31 pts | -3.21 a +2.59 | 2 |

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

El periodo sigue abierto (2.3 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.16 pts (IC95 -2.65 a +2.33; n=112, 64 eventos, 2 perdidas)
- Conservadora: -0.31 pts (IC95 -3.21 a +2.59; n=96, 62 eventos, 2 perdidas)
