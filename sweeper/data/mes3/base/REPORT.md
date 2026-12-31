# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 4.8 de 28 | corridas: 131
- Dias efectivos (con datos para ver llenados): 4.8 de 4.8
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 177 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 131 corridas
- Capital inicial: $1,000.00 | valor actual: $1,027.78 | P&L: $+27.78 (+2.78%)
- Efectivo libre: $412.47 | en ordenes abiertas: $564.34 (11) | en posiciones: $51.18 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 151 colocadas, 25 llenadas, 2 que solo se habrian llenado en la lectura optimista, 115 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 3 | 99.40c | 100.00% | 43.8-100.0% | +0.60 pts | $+0.92 | 0.21 |
| deportes_previo | 15 | 98.00c | 100.00% | 79.6-100.0% | +2.00 pts | $+15.52 | 0.25 |
| post_fin_95_97 | 6 | 96.33c | 100.00% | 61.0-100.0% | +3.67 pts | $+11.55 | 0.62 |
| TOTAL | 24 | 97.76c | 100.00% | 86.2-100.0% | +2.24 pts | $+27.99 | 0.34 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.18 | 97.1c | 96.7c | deportes_previo |  | Spread: FC Felgueiras (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 1963 | sin dato: 0 | abiertas: 1868 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 735 | 219 | 98.95c | 99.46% | +0.51 pts | -0.01 a +1.02 | 4 |
| cripto_cierre | optimista | 169 | 71 | 98.53c | 97.63% | -0.90 pts | -3.19 a +1.38 | 4 |
| cripto_cierre | conservadora | 149 | 70 | 98.42c | 97.32% | -1.10 pts | -3.69 a +1.49 | 4 |
| deportes_previo | todas | 993 | 351 | 98.07c | 97.99% | -0.08 pts | -1.27 a +1.10 | 20 |
| deportes_previo | optimista | 49 | 43 | 98.07c | 97.96% | -0.11 pts | -4.12 a +3.90 | 1 |
| deportes_previo | conservadora | 46 | 42 | 98.02c | 97.83% | -0.20 pts | -4.46 a +4.07 | 1 |
| otros_cierre | todas | 195 | 74 | 98.74c | 100.00% | +1.26 pts | +1.12 a +1.40 | 0 |
| otros_cierre | optimista | 19 | 11 | 98.68c | 100.00% | +1.32 pts | +0.89 a +1.74 | 0 |
| otros_cierre | conservadora | 18 | 10 | 98.68c | 100.00% | +1.32 pts | +0.88 a +1.77 | 0 |
| post_fin_95_97 | todas | 40 | 29 | 96.05c | 100.00% | +3.95 pts | +3.72 a +4.18 | 0 |
| post_fin_95_97 | optimista | 12 | 11 | 96.10c | 100.00% | +3.90 pts | +3.48 a +4.32 | 0 |
| post_fin_95_97 | conservadora | 11 | 10 | 96.15c | 100.00% | +3.85 pts | +3.41 a +4.28 | 0 |
| TOTAL | todas | 1963 | 670 | 98.42c | 98.78% | +0.35 pts | -0.28 a +0.99 | 24 |
| TOTAL | optimista | 249 | 135 | 98.34c | 97.99% | -0.35 pts | -2.08 a +1.39 | 5 |
| TOTAL | conservadora | 224 | 131 | 98.25c | 97.77% | -0.48 pts | -2.40 a +1.45 | 5 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.8c -> pago 0.0 | deportes_previo | Spread: Kidderminster Harriers FC (-3.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.7c -> pago 0.0 | deportes_previo | Spread: Sheffield Wednesday FC (-3.5)
- 97.6c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $51,000 on December 30?
- 97.5c -> pago 0.0 | deportes_previo | Spread: Murray State Racers (-34.5)
- 97.5c -> pago 0.0 | deportes_previo | Spread: UC Irvine Anteaters (-33.5)

## Veredicto

El periodo sigue abierto (4.8 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.35 pts (IC95 -2.08 a +1.39; n=249, 135 eventos, 5 perdidas)
- Conservadora: -0.48 pts (IC95 -2.40 a +1.45; n=224, 131 eventos, 5 perdidas)
