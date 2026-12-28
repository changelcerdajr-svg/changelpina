# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 1.6 de 28 | corridas: 46
- Dias efectivos (con datos para ver llenados): 1.6 de 1.6
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 56 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 46 corridas
- Capital inicial: $1,000.00 | valor actual: $1,006.39 | P&L: $+6.39 (+0.64%)
- Efectivo libre: $402.56 | en ordenes abiertas: $553.51 (11) | en posiciones: $50.32 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 62 colocadas, 6 llenadas, 2 que solo se habrian llenado en la lectura optimista, 45 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| deportes_previo | 3 | 98.23c | 100.00% | 43.8-100.0% | +1.77 pts | $+2.71 | 0.21 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 5 | 97.52c | 100.00% | 56.6-100.0% | +2.48 pts | $+6.39 | 0.36 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.32 | 98.7c | 98.7c | cripto_cierre |  | Bitcoin Up or Down - December 27, 10:00PM-10:05PM ET |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 446 | sin dato: 0 | abiertas: 367 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 197 | 69 | 99.21c | 100.00% | +0.79 pts | +0.66 a +0.91 | 0 |
| cripto_cierre | optimista | 31 | 14 | 98.76c | 100.00% | +1.24 pts | +1.00 a +1.48 | 0 |
| cripto_cierre | conservadora | 22 | 13 | 98.41c | 100.00% | +1.59 pts | +1.25 a +1.92 | 0 |
| deportes_previo | todas | 228 | 70 | 98.11c | 97.37% | -0.75 pts | -4.35 a +2.86 | 6 |
| deportes_previo | optimista | 18 | 16 | 97.93c | 100.00% | +2.07 pts | +1.66 a +2.49 | 0 |
| deportes_previo | conservadora | 16 | 16 | 97.78c | 100.00% | +2.22 pts | +1.78 a +2.66 | 0 |
| otros_cierre | todas | 10 | 6 | 98.81c | 100.00% | +1.19 pts | +0.62 a +1.76 | 0 |
| post_fin_95_97 | todas | 11 | 6 | 96.05c | 100.00% | +3.95 pts | +3.30 a +4.59 | 0 |
| post_fin_95_97 | optimista | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| post_fin_95_97 | conservadora | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| TOTAL | todas | 446 | 150 | 98.57c | 98.65% | +0.09 pts | -1.75 a +1.93 | 6 |
| TOTAL | optimista | 53 | 33 | 98.31c | 100.00% | +1.69 pts | +1.38 a +2.00 | 0 |
| TOTAL | conservadora | 42 | 32 | 98.00c | 100.00% | +2.00 pts | +1.69 a +2.31 | 0 |

Peores casos del registro sombra:

- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Spurs (-31.5)
- 97.3c -> pago 0.0 | deportes_previo | Spread: CD Santa Clara (-3.5)
- 97.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-8.5)

## Veredicto

El periodo sigue abierto (1.6 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.69 pts (IC95 +1.38 a +2.00; n=53, 33 eventos, 0 perdidas)
- Conservadora: +2.00 pts (IC95 +1.69 a +2.31; n=42, 32 eventos, 0 perdidas)
