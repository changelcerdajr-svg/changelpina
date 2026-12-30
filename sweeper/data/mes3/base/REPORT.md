# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 3.8 de 28 | corridas: 104
- Dias efectivos (con datos para ver llenados): 3.8 de 3.8
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 137 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 104 corridas
- Capital inicial: $1,000.00 | valor actual: $1,020.99 | P&L: $+20.99 (+2.10%)
- Efectivo libre: $408.39 | en ordenes abiertas: $612.59 (12) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 122 colocadas, 18 llenadas, 2 que solo se habrian llenado en la lectura optimista, 92 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 13 | 98.14c | 100.00% | 77.2-100.0% | +1.86 pts | $+12.42 | 0.25 |
| post_fin_95_97 | 4 | 96.22c | 100.00% | 51.0-100.0% | +3.78 pts | $+7.90 | 0.62 |
| TOTAL | 18 | 97.75c | 100.00% | 82.4-100.0% | +2.25 pts | $+20.99 | 0.32 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 1540 | sin dato: 0 | abiertas: 435 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 594 | 178 | 98.99c | 99.66% | +0.67 pts | +0.20 a +1.14 | 2 |
| cripto_cierre | optimista | 138 | 60 | 98.57c | 98.55% | -0.02 pts | -2.06 a +2.02 | 2 |
| cripto_cierre | conservadora | 122 | 59 | 98.45c | 98.36% | -0.09 pts | -2.40 a +2.21 | 2 |
| deportes_previo | todas | 755 | 281 | 98.09c | 97.75% | -0.34 pts | -1.84 a +1.16 | 17 |
| deportes_previo | optimista | 37 | 34 | 98.18c | 97.30% | -0.89 pts | -6.18 a +4.41 | 1 |
| deportes_previo | conservadora | 34 | 33 | 98.13c | 97.06% | -1.07 pts | -6.82 a +4.69 | 1 |
| otros_cierre | todas | 158 | 56 | 98.78c | 100.00% | +1.22 pts | +1.08 a +1.36 | 0 |
| otros_cierre | optimista | 17 | 10 | 98.56c | 100.00% | +1.44 pts | +1.06 a +1.82 | 0 |
| otros_cierre | conservadora | 16 | 9 | 98.54c | 100.00% | +1.46 pts | +1.05 a +1.86 | 0 |
| post_fin_95_97 | todas | 33 | 23 | 96.06c | 100.00% | +3.94 pts | +3.68 a +4.20 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 1540 | 535 | 98.46c | 98.77% | +0.30 pts | -0.46 a +1.06 | 19 |
| TOTAL | optimista | 202 | 112 | 98.37c | 98.51% | +0.15 pts | -1.55 a +1.84 | 3 |
| TOTAL | conservadora | 181 | 108 | 98.28c | 98.34% | +0.06 pts | -1.83 a +1.95 | 3 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.8c -> pago 0.0 | deportes_previo | Spread: Kidderminster Harriers FC (-3.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.7c -> pago 0.0 | deportes_previo | Spread: Sheffield Wednesday FC (-3.5)
- 97.5c -> pago 0.0 | deportes_previo | Spread: Murray State Racers (-34.5)
- 97.5c -> pago 0.0 | deportes_previo | Spread: UC Irvine Anteaters (-33.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)

## Veredicto

El periodo sigue abierto (3.8 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.15 pts (IC95 -1.55 a +1.84; n=202, 112 eventos, 3 perdidas)
- Conservadora: +0.06 pts (IC95 -1.83 a +1.95; n=181, 108 eventos, 3 perdidas)
