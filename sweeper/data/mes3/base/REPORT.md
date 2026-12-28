# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 2.1 de 28 | corridas: 58
- Dias efectivos (con datos para ver llenados): 2.1 de 2.1
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 58 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 58 corridas
- Capital inicial: $1,000.00 | valor actual: $1,010.66 | P&L: $+10.66 (+1.07%)
- Efectivo libre: $254.63 | en ordenes abiertas: $705.70 (14) | en posiciones: $50.33 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 70 colocadas, 10 llenadas, 2 que solo se habrian llenado en la lectura optimista, 46 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 6 | 97.95c | 100.00% | 61.0-100.0% | +2.05 pts | $+6.32 | 0.23 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 9 | 97.70c | 100.00% | 70.1-100.0% | +2.30 pts | $+10.66 | 0.29 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.33 | 99.0c | 99.0c | deportes_previo |  | Spread: Hartlepool United FC (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 585 | sin dato: 0 | abiertas: 432 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 300 | 88 | 99.13c | 99.33% | +0.21 pts | -0.73 a +1.14 | 2 |
| cripto_cierre | optimista | 56 | 23 | 98.66c | 96.43% | -2.23 pts | -7.45 a +2.99 | 2 |
| cripto_cierre | conservadora | 46 | 22 | 98.47c | 95.65% | -2.82 pts | -9.14 a +3.50 | 2 |
| deportes_previo | todas | 245 | 77 | 98.11c | 97.55% | -0.56 pts | -3.92 a +2.79 | 6 |
| deportes_previo | optimista | 20 | 18 | 97.97c | 100.00% | +2.04 pts | +1.65 a +2.42 | 0 |
| deportes_previo | conservadora | 18 | 18 | 97.84c | 100.00% | +2.16 pts | +1.75 a +2.57 | 0 |
| otros_cierre | todas | 21 | 8 | 98.93c | 100.00% | +1.07 pts | +0.74 a +1.40 | 0 |
| post_fin_95_97 | todas | 19 | 13 | 96.11c | 100.00% | +3.89 pts | +3.52 a +4.26 | 0 |
| post_fin_95_97 | optimista | 6 | 5 | 96.32c | 100.00% | +3.68 pts | +3.27 a +4.09 | 0 |
| post_fin_95_97 | conservadora | 5 | 4 | 96.48c | 100.00% | +3.52 pts | +3.25 a +3.79 | 0 |
| TOTAL | todas | 585 | 185 | 98.60c | 98.63% | +0.04 pts | -1.45 a +1.52 | 8 |
| TOTAL | optimista | 82 | 46 | 98.32c | 97.56% | -0.76 pts | -4.19 a +2.67 | 2 |
| TOTAL | conservadora | 69 | 44 | 98.16c | 97.10% | -1.06 pts | -5.13 a +3.00 | 2 |

Peores casos del registro sombra:

- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Spurs (-31.5)
- 97.4c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET
- 97.3c -> pago 0.0 | deportes_previo | Spread: CD Santa Clara (-3.5)
- 97.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-8.5)

## Veredicto

El periodo sigue abierto (2.1 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.76 pts (IC95 -4.19 a +2.67; n=82, 46 eventos, 2 perdidas)
- Conservadora: -1.06 pts (IC95 -5.13 a +3.00; n=69, 44 eventos, 2 perdidas)
