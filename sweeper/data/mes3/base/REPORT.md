# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 2.6 de 28 | corridas: 71
- Dias efectivos (con datos para ver llenados): 2.6 de 2.6
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 78 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 71 corridas
- Capital inicial: $1,000.00 | valor actual: $1,016.56 | P&L: $+16.56 (+1.66%)
- Efectivo libre: $306.08 | en ordenes abiertas: $555.81 (11) | en posiciones: $151.24 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 84 colocadas, 15 llenadas, 2 que solo se habrian llenado en la lectura optimista, 58 expiradas, 0 sin dato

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
| $50.18 | 99.5c | 99.5c | deportes_previo |  | Mississippi Valley State Delta Devils vs. Texas Tech Red Raiders |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 827 | sin dato: 0 | abiertas: 470 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 387 | 113 | 99.02c | 99.48% | +0.47 pts | -0.26 a +1.19 | 2 |
| cripto_cierre | optimista | 85 | 39 | 98.53c | 97.65% | -0.88 pts | -4.22 a +2.45 | 2 |
| cripto_cierre | conservadora | 72 | 38 | 98.34c | 97.22% | -1.12 pts | -5.05 a +2.80 | 2 |
| deportes_previo | todas | 343 | 128 | 98.09c | 97.38% | -0.71 pts | -3.40 a +1.98 | 9 |
| deportes_previo | optimista | 28 | 25 | 98.12c | 100.00% | +1.88 pts | +1.57 a +2.19 | 0 |
| deportes_previo | conservadora | 26 | 25 | 98.04c | 100.00% | +1.96 pts | +1.62 a +2.29 | 0 |
| otros_cierre | todas | 77 | 22 | 98.97c | 100.00% | +1.03 pts | +0.83 a +1.22 | 0 |
| otros_cierre | optimista | 10 | 4 | 98.43c | 100.00% | +1.57 pts | +1.23 a +1.91 | 0 |
| otros_cierre | conservadora | 10 | 4 | 98.43c | 100.00% | +1.57 pts | +1.23 a +1.91 | 0 |
| post_fin_95_97 | todas | 20 | 14 | 96.06c | 100.00% | +3.94 pts | +3.57 a +4.31 | 0 |
| post_fin_95_97 | optimista | 7 | 6 | 96.14c | 100.00% | +3.86 pts | +3.35 a +4.37 | 0 |
| post_fin_95_97 | conservadora | 6 | 5 | 96.25c | 100.00% | +3.75 pts | +3.22 a +4.28 | 0 |
| TOTAL | todas | 827 | 275 | 98.56c | 98.67% | +0.11 pts | -1.06 a +1.28 | 11 |
| TOTAL | optimista | 130 | 73 | 98.30c | 98.46% | +0.16 pts | -1.99 a +2.30 | 2 |
| TOTAL | conservadora | 114 | 71 | 98.17c | 98.25% | +0.07 pts | -2.37 a +2.52 | 2 |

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

El periodo sigue abierto (2.6 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.16 pts (IC95 -1.99 a +2.30; n=130, 73 eventos, 2 perdidas)
- Conservadora: +0.07 pts (IC95 -2.37 a +2.52; n=114, 71 eventos, 2 perdidas)
