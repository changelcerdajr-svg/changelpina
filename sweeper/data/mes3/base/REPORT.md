# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 5.1 de 28 | corridas: 140
- Dias efectivos (con datos para ver llenados): 5.1 de 5.1
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 194 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 140 corridas
- Capital inicial: $1,000.00 | valor actual: $1,029.52 | P&L: $+29.52 (+2.95%)
- Efectivo libre: $207.17 | en ordenes abiertas: $719.58 (14) | en posiciones: $102.77 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 159 colocadas, 27 llenadas, 2 que solo se habrian llenado en la lectura optimista, 118 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 3 | 99.40c | 100.00% | 43.8-100.0% | +0.60 pts | $+0.92 | 0.21 |
| deportes_previo | 16 | 97.94c | 100.00% | 80.6-100.0% | +2.06 pts | $+17.05 | 0.25 |
| post_fin_95_97 | 6 | 96.33c | 100.00% | 61.0-100.0% | +3.67 pts | $+11.55 | 0.62 |
| TOTAL | 25 | 97.73c | 100.00% | 86.7-100.0% | +2.27 pts | $+29.52 | 0.34 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.40 | 98.8c | 98.8c | deportes_previo |  | Louisville Cardinals vs. Boston College Eagles (W) |
| $51.38 | 97.2c | 97.2c | deportes_previo |  | Tennessee Volunteers vs. Texas A&M Aggies (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 2007 | sin dato: 0 | abiertas: 2351 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 756 | 236 | 98.94c | 99.34% | +0.40 pts | -0.26 a +1.05 | 5 |
| cripto_cierre | optimista | 171 | 72 | 98.54c | 97.08% | -1.46 pts | -4.39 a +1.47 | 5 |
| cripto_cierre | conservadora | 151 | 71 | 98.42c | 96.69% | -1.73 pts | -5.05 a +1.58 | 5 |
| deportes_previo | todas | 1007 | 354 | 98.07c | 97.91% | -0.15 pts | -1.34 a +1.03 | 21 |
| deportes_previo | optimista | 51 | 44 | 98.03c | 98.04% | +0.01 pts | -3.85 a +3.86 | 1 |
| deportes_previo | conservadora | 48 | 43 | 97.98c | 97.92% | -0.06 pts | -4.16 a +4.03 | 1 |
| otros_cierre | todas | 202 | 77 | 98.73c | 100.00% | +1.27 pts | +1.14 a +1.41 | 0 |
| otros_cierre | optimista | 20 | 12 | 98.67c | 100.00% | +1.33 pts | +0.93 a +1.72 | 0 |
| otros_cierre | conservadora | 19 | 11 | 98.67c | 100.00% | +1.33 pts | +0.91 a +1.75 | 0 |
| post_fin_95_97 | todas | 42 | 30 | 96.00c | 100.00% | +4.00 pts | +3.76 a +4.24 | 0 |
| post_fin_95_97 | optimista | 12 | 11 | 96.10c | 100.00% | +3.90 pts | +3.48 a +4.32 | 0 |
| post_fin_95_97 | conservadora | 11 | 10 | 96.15c | 100.00% | +3.85 pts | +3.41 a +4.28 | 0 |
| TOTAL | todas | 2007 | 694 | 98.42c | 98.70% | +0.28 pts | -0.36 a +0.93 | 26 |
| TOTAL | optimista | 254 | 138 | 98.33c | 97.64% | -0.69 pts | -2.81 a +1.43 | 6 |
| TOTAL | conservadora | 229 | 134 | 98.24c | 97.38% | -0.86 pts | -3.21 a +1.49 | 6 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.7c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $50,000 on December 30?
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.9c -> pago 0.0 | deportes_previo | Central Coast Mariners FC vs. Melbourne City FC: O/U 6.5
- 97.8c -> pago 0.0 | deportes_previo | Spread: Kidderminster Harriers FC (-3.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.7c -> pago 0.0 | deportes_previo | Spread: Sheffield Wednesday FC (-3.5)
- 97.6c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $51,000 on December 30?

## Veredicto

El periodo sigue abierto (5.1 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.69 pts (IC95 -2.81 a +1.43; n=254, 138 eventos, 6 perdidas)
- Conservadora: -0.86 pts (IC95 -3.21 a +1.49; n=229, 134 eventos, 6 perdidas)
