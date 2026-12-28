# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 1.9 de 28 | corridas: 54
- Dias efectivos (con datos para ver llenados): 1.9 de 1.9
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 56 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 54 corridas
- Capital inicial: $1,000.00 | valor actual: $1,009.79 | P&L: $+9.79 (+0.98%)
- Efectivo libre: $405.52 | en ordenes abiertas: $553.90 (11) | en posiciones: $50.32 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 66 colocadas, 9 llenadas, 2 que solo se habrian llenado en la lectura optimista, 46 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 5 | 97.90c | 100.00% | 56.6-100.0% | +2.10 pts | $+5.39 | 0.22 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 8 | 97.64c | 100.00% | 67.6-100.0% | +2.36 pts | $+9.74 | 0.29 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.32 | 98.2c | 98.3c | deportes_previo |  | Spread: Arema FC (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 577 | sin dato: 0 | abiertas: 335 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 296 | 86 | 99.14c | 99.32% | +0.19 pts | -0.76 a +1.14 | 2 |
| cripto_cierre | optimista | 55 | 23 | 98.66c | 96.36% | -2.30 pts | -7.59 a +3.00 | 2 |
| cripto_cierre | conservadora | 46 | 22 | 98.47c | 95.65% | -2.82 pts | -9.14 a +3.50 | 2 |
| deportes_previo | todas | 242 | 75 | 98.10c | 97.52% | -0.58 pts | -3.98 a +2.81 | 6 |
| deportes_previo | optimista | 19 | 17 | 97.91c | 100.00% | +2.09 pts | +1.69 a +2.48 | 0 |
| deportes_previo | conservadora | 17 | 17 | 97.77c | 100.00% | +2.23 pts | +1.82 a +2.64 | 0 |
| otros_cierre | todas | 20 | 8 | 98.90c | 100.00% | +1.10 pts | +0.76 a +1.44 | 0 |
| post_fin_95_97 | todas | 19 | 13 | 96.11c | 100.00% | +3.89 pts | +3.52 a +4.26 | 0 |
| post_fin_95_97 | optimista | 6 | 5 | 96.32c | 100.00% | +3.68 pts | +3.27 a +4.09 | 0 |
| post_fin_95_97 | conservadora | 5 | 4 | 96.48c | 100.00% | +3.52 pts | +3.25 a +3.79 | 0 |
| TOTAL | todas | 577 | 181 | 98.60c | 98.61% | +0.02 pts | -1.49 a +1.52 | 8 |
| TOTAL | optimista | 80 | 45 | 98.31c | 97.50% | -0.81 pts | -4.32 a +2.71 | 2 |
| TOTAL | conservadora | 68 | 43 | 98.15c | 97.06% | -1.09 pts | -5.22 a +3.04 | 2 |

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

El periodo sigue abierto (1.9 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.81 pts (IC95 -4.32 a +2.71; n=80, 45 eventos, 2 perdidas)
- Conservadora: -1.09 pts (IC95 -5.22 a +3.04; n=68, 43 eventos, 2 perdidas)
