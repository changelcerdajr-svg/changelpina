# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 4.3 de 28 | corridas: 118
- Dias efectivos (con datos para ver llenados): 4.3 de 4.3
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 160 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 118 corridas
- Capital inicial: $1,000.00 | valor actual: $1,021.01 | P&L: $+21.01 (+2.10%)
- Efectivo libre: $309.11 | en ordenes abiertas: $560.31 (11) | en posiciones: $153.15 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 139 colocadas, 22 llenadas, 2 que solo se habrian llenado en la lectura optimista, 106 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 14 | 98.06c | 100.00% | 78.5-100.0% | +1.94 pts | $+14.00 | 0.24 |
| post_fin_95_97 | 4 | 96.22c | 100.00% | 51.0-100.0% | +3.78 pts | $+7.90 | 0.62 |
| TOTAL | 19 | 97.71c | 100.00% | 83.2-100.0% | +2.29 pts | $+22.56 | 0.31 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.05 | 96.6c | 92.5c | post_fin_95_97 |  | Will the highest temperature in Chicago be between 36°F and 37°F on December 30? |
| $51.05 | 96.5c | 99.0c | post_fin_95_97 |  | Will the highest temperature in Houston be between 66°F and 67°F on December 30? |
| $51.05 | 97.1c | 95.7c | deportes_previo |  | Fordham Rams vs. Rhode Island Rams (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 1702 | sin dato: 0 | abiertas: 517 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 685 | 208 | 98.98c | 99.71% | +0.73 pts | +0.32 a +1.14 | 2 |
| cripto_cierre | optimista | 156 | 67 | 98.54c | 98.72% | +0.18 pts | -1.63 a +1.98 | 2 |
| cripto_cierre | conservadora | 138 | 66 | 98.42c | 98.55% | +0.13 pts | -1.91 a +2.16 | 2 |
| deportes_previo | todas | 813 | 301 | 98.08c | 97.79% | -0.29 pts | -1.70 a +1.12 | 18 |
| deportes_previo | optimista | 42 | 38 | 98.16c | 97.62% | -0.55 pts | -5.21 a +4.12 | 1 |
| deportes_previo | conservadora | 39 | 37 | 98.11c | 97.44% | -0.68 pts | -5.70 a +4.34 | 1 |
| otros_cierre | todas | 168 | 60 | 98.80c | 100.00% | +1.20 pts | +1.05 a +1.34 | 0 |
| otros_cierre | optimista | 19 | 11 | 98.68c | 100.00% | +1.32 pts | +0.89 a +1.74 | 0 |
| otros_cierre | conservadora | 18 | 10 | 98.68c | 100.00% | +1.32 pts | +0.88 a +1.77 | 0 |
| post_fin_95_97 | todas | 36 | 26 | 96.02c | 100.00% | +3.98 pts | +3.72 a +4.23 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 1702 | 592 | 98.47c | 98.82% | +0.36 pts | -0.34 a +1.05 | 20 |
| TOTAL | optimista | 227 | 124 | 98.37c | 98.68% | +0.31 pts | -1.20 a +1.81 | 3 |
| TOTAL | conservadora | 204 | 120 | 98.28c | 98.53% | +0.25 pts | -1.43 a +1.92 | 3 |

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

El periodo sigue abierto (4.3 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.31 pts (IC95 -1.20 a +1.81; n=227, 124 eventos, 3 perdidas)
- Conservadora: +0.25 pts (IC95 -1.43 a +1.92; n=204, 120 eventos, 3 perdidas)
