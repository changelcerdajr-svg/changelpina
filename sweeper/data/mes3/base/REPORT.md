# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 4.2 de 28 | corridas: 116
- Dias efectivos (con datos para ver llenados): 4.2 de 4.2
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 158 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 116 corridas
- Capital inicial: $1,000.00 | valor actual: $1,017.89 | P&L: $+17.89 (+1.79%)
- Efectivo libre: $307.53 | en ordenes abiertas: $509.26 (10) | en posiciones: $204.20 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 138 colocadas, 22 llenadas, 2 que solo se habrian llenado en la lectura optimista, 106 expiradas, 0 sin dato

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

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.05 | 96.6c | 92.5c | post_fin_95_97 |  | Will the highest temperature in Chicago be between 36°F and 37°F on December 30? |
| $51.05 | 96.5c | 94.7c | post_fin_95_97 |  | Will the highest temperature in Houston be between 66°F and 67°F on December 30? |
| $51.05 | 97.0c | 97.0c | deportes_previo |  | Hapoel Haifa FC vs. Maccabi Netanya FC: O/U 6.5 |
| $51.05 | 97.1c | 97.1c | deportes_previo |  | Fordham Rams vs. Rhode Island Rams (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 1667 | sin dato: 0 | abiertas: 511 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 682 | 205 | 98.98c | 99.71% | +0.73 pts | +0.32 a +1.14 | 2 |
| cripto_cierre | optimista | 154 | 65 | 98.53c | 98.70% | +0.17 pts | -1.66 a +2.00 | 2 |
| cripto_cierre | conservadora | 136 | 64 | 98.41c | 98.53% | +0.12 pts | -1.95 a +2.19 | 2 |
| deportes_previo | todas | 781 | 287 | 98.09c | 97.70% | -0.39 pts | -1.86 a +1.07 | 18 |
| deportes_previo | optimista | 40 | 36 | 98.22c | 97.50% | -0.72 pts | -5.62 a +4.18 | 1 |
| deportes_previo | conservadora | 37 | 35 | 98.17c | 97.30% | -0.87 pts | -6.16 a +4.42 | 1 |
| otros_cierre | todas | 168 | 60 | 98.80c | 100.00% | +1.20 pts | +1.05 a +1.34 | 0 |
| otros_cierre | optimista | 19 | 11 | 98.68c | 100.00% | +1.32 pts | +0.89 a +1.74 | 0 |
| otros_cierre | conservadora | 18 | 10 | 98.68c | 100.00% | +1.32 pts | +0.88 a +1.77 | 0 |
| post_fin_95_97 | todas | 36 | 26 | 96.02c | 100.00% | +3.98 pts | +3.72 a +4.23 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 1667 | 575 | 98.48c | 98.80% | +0.32 pts | -0.39 a +1.03 | 20 |
| TOTAL | optimista | 223 | 120 | 98.38c | 98.65% | +0.28 pts | -1.25 a +1.81 | 3 |
| TOTAL | conservadora | 200 | 116 | 98.28c | 98.50% | +0.22 pts | -1.49 a +1.93 | 3 |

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

El periodo sigue abierto (4.2 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.28 pts (IC95 -1.25 a +1.81; n=223, 120 eventos, 3 perdidas)
- Conservadora: +0.22 pts (IC95 -1.49 a +1.93; n=200, 116 eventos, 3 perdidas)
