# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 4.7 de 28 | corridas: 130
- Dias efectivos (con datos para ver llenados): 4.7 de 4.7
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 176 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 130 corridas
- Capital inicial: $1,000.00 | valor actual: $1,023.55 | P&L: $+23.55 (+2.36%)
- Efectivo libre: $310.11 | en ordenes abiertas: $560.96 (11) | en posiciones: $153.28 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 144 colocadas, 25 llenadas, 2 que solo se habrian llenado en la lectura optimista, 108 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 3 | 99.40c | 100.00% | 43.8-100.0% | +0.60 pts | $+0.92 | 0.21 |
| deportes_previo | 15 | 98.00c | 100.00% | 79.6-100.0% | +2.00 pts | $+15.52 | 0.25 |
| post_fin_95_97 | 4 | 96.22c | 100.00% | 51.0-100.0% | +3.78 pts | $+7.90 | 0.62 |
| TOTAL | 22 | 97.87c | 100.00% | 85.1-100.0% | +2.13 pts | $+24.34 | 0.31 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.05 | 96.6c | 92.5c | post_fin_95_97 |  | Will the highest temperature in Chicago be between 36°F and 37°F on December 30? |
| $51.05 | 96.5c | 99.7c | post_fin_95_97 |  | Will the highest temperature in Houston be between 66°F and 67°F on December 30? |
| $51.18 | 97.1c | 96.5c | deportes_previo |  | Spread: FC Felgueiras (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 1954 | sin dato: 0 | abiertas: 1856 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 734 | 218 | 98.95c | 99.46% | +0.50 pts | -0.01 a +1.02 | 4 |
| cripto_cierre | optimista | 169 | 71 | 98.53c | 97.63% | -0.90 pts | -3.19 a +1.38 | 4 |
| cripto_cierre | conservadora | 149 | 70 | 98.42c | 97.32% | -1.10 pts | -3.69 a +1.49 | 4 |
| deportes_previo | todas | 993 | 351 | 98.07c | 97.99% | -0.08 pts | -1.27 a +1.10 | 20 |
| deportes_previo | optimista | 49 | 43 | 98.07c | 97.96% | -0.11 pts | -4.12 a +3.90 | 1 |
| deportes_previo | conservadora | 46 | 42 | 98.02c | 97.83% | -0.20 pts | -4.46 a +4.07 | 1 |
| otros_cierre | todas | 191 | 73 | 98.76c | 100.00% | +1.24 pts | +1.11 a +1.38 | 0 |
| otros_cierre | optimista | 19 | 11 | 98.68c | 100.00% | +1.32 pts | +0.89 a +1.74 | 0 |
| otros_cierre | conservadora | 18 | 10 | 98.68c | 100.00% | +1.32 pts | +0.88 a +1.77 | 0 |
| post_fin_95_97 | todas | 36 | 26 | 96.02c | 100.00% | +3.98 pts | +3.72 a +4.23 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 1954 | 665 | 98.43c | 98.77% | +0.34 pts | -0.29 a +0.98 | 24 |
| TOTAL | optimista | 247 | 133 | 98.35c | 97.98% | -0.38 pts | -2.12 a +1.37 | 5 |
| TOTAL | conservadora | 222 | 129 | 98.26c | 97.75% | -0.51 pts | -2.45 a +1.43 | 5 |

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

El periodo sigue abierto (4.7 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.38 pts (IC95 -2.12 a +1.37; n=247, 133 eventos, 5 perdidas)
- Conservadora: -0.51 pts (IC95 -2.45 a +1.43; n=222, 129 eventos, 5 perdidas)
