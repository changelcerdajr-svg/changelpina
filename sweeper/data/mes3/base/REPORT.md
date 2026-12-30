# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 4.0 de 28 | corridas: 108
- Dias efectivos (con datos para ver llenados): 4.0 de 4.0
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 143 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 108 corridas
- Capital inicial: $1,000.00 | valor actual: $1,020.99 | P&L: $+20.99 (+2.10%)
- Efectivo libre: $408.39 | en ordenes abiertas: $612.59 (12) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 125 colocadas, 18 llenadas, 2 que solo se habrian llenado en la lectura optimista, 95 expiradas, 0 sin dato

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

- Resueltas: 1558 | sin dato: 0 | abiertas: 451 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 601 | 182 | 98.97c | 99.67% | +0.69 pts | +0.23 a +1.16 | 2 |
| cripto_cierre | optimista | 139 | 60 | 98.56c | 98.56% | +0.00 pts | -2.02 a +2.03 | 2 |
| cripto_cierre | conservadora | 123 | 59 | 98.45c | 98.37% | -0.07 pts | -2.36 a +2.22 | 2 |
| deportes_previo | todas | 761 | 282 | 98.09c | 97.77% | -0.32 pts | -1.81 a +1.16 | 17 |
| deportes_previo | optimista | 37 | 34 | 98.18c | 97.30% | -0.89 pts | -6.18 a +4.41 | 1 |
| deportes_previo | conservadora | 34 | 33 | 98.13c | 97.06% | -1.07 pts | -6.82 a +4.69 | 1 |
| otros_cierre | todas | 161 | 58 | 98.78c | 100.00% | +1.22 pts | +1.08 a +1.36 | 0 |
| otros_cierre | optimista | 17 | 10 | 98.56c | 100.00% | +1.44 pts | +1.06 a +1.82 | 0 |
| otros_cierre | conservadora | 16 | 9 | 98.54c | 100.00% | +1.46 pts | +1.05 a +1.86 | 0 |
| post_fin_95_97 | todas | 35 | 25 | 96.05c | 100.00% | +3.95 pts | +3.69 a +4.20 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 1558 | 544 | 98.46c | 98.78% | +0.33 pts | -0.43 a +1.08 | 19 |
| TOTAL | optimista | 203 | 112 | 98.36c | 98.52% | +0.16 pts | -1.53 a +1.84 | 3 |
| TOTAL | conservadora | 182 | 108 | 98.28c | 98.35% | +0.07 pts | -1.80 a +1.95 | 3 |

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

El periodo sigue abierto (4.0 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.16 pts (IC95 -1.53 a +1.84; n=203, 112 eventos, 3 perdidas)
- Conservadora: +0.07 pts (IC95 -1.80 a +1.95; n=182, 108 eventos, 3 perdidas)
