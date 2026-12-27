# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 0.7 de 28 | corridas: 22
- Dias efectivos (con datos para ver llenados): 0.7 de 0.7
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 30 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 22 corridas
- Capital inicial: $1,000.00 | valor actual: $999.92 | P&L: $-0.08 (-0.01%)
- Efectivo libre: $300.42 | en ordenes abiertas: $550.08 (11) | en posiciones: $150.00 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 31 colocadas, 4 llenadas, 0 que solo se habrian llenado en la lectura optimista, 16 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| deportes_previo | 1 | 99.00c | 100.00% | 20.7-100.0% | +1.00 pts | $+0.51 | 0.14 |
| TOTAL | 1 | 99.00c | 100.00% | 20.7-100.0% | +1.00 pts | $+0.51 | 0.14 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.00 | 96.2c | 99.1c | post_fin_95_97 |  | Will the highest temperature in Dallas be between 72°F and 73°F on December 26? |
| $50.00 | 96.7c | 93.1c | post_fin_95_97 |  | Will the highest temperature in Austin be between 72°F and 73°F on December 26? |
| $50.00 | 97.7c | 97.2c | deportes_previo |  | Melbourne City FC vs. Auckland FC: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 141 | sin dato: 0 | abiertas: 379 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 87 | 21 | 99.25c | 100.00% | +0.75 pts | +0.56 a +0.94 | 0 |
| cripto_cierre | optimista | 10 | 5 | 98.98c | 100.00% | +1.02 pts | +0.70 a +1.34 | 0 |
| cripto_cierre | conservadora | 7 | 5 | 98.69c | 100.00% | +1.31 pts | +0.77 a +1.86 | 0 |
| deportes_previo | todas | 49 | 21 | 97.86c | 100.00% | +2.14 pts | +1.78 a +2.51 | 0 |
| deportes_previo | optimista | 7 | 6 | 97.87c | 100.00% | +2.13 pts | +1.43 a +2.83 | 0 |
| deportes_previo | conservadora | 6 | 6 | 97.70c | 100.00% | +2.30 pts | +1.67 a +2.93 | 0 |
| otros_cierre | todas | 2 | 2 | 99.10c | 100.00% | +0.90 pts | -0.08 a +1.88 | 0 |
| post_fin_95_97 | todas | 3 | 2 | 95.50c | 100.00% | +4.50 pts | +3.19 a +5.81 | 0 |
| TOTAL | todas | 141 | 46 | 98.69c | 100.00% | +1.31 pts | +1.01 a +1.61 | 0 |
| TOTAL | optimista | 17 | 11 | 98.52c | 100.00% | +1.48 pts | +1.02 a +1.94 | 0 |
| TOTAL | conservadora | 13 | 11 | 98.23c | 100.00% | +1.77 pts | +1.30 a +2.24 | 0 |

## Veredicto

El periodo sigue abierto (0.7 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.48 pts (IC95 +1.02 a +1.94; n=17, 11 eventos, 0 perdidas)
- Conservadora: +1.77 pts (IC95 +1.30 a +2.24; n=13, 11 eventos, 0 perdidas)
