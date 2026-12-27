# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 0.7 de 28 | corridas: 20
- Dias efectivos (con datos para ver llenados): 0.7 de 0.7
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 28 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 20 corridas
- Capital inicial: $1,000.00 | valor actual: $1,000.15 | P&L: $+0.15 (+0.02%)
- Efectivo libre: $300.42 | en ordenes abiertas: $600.08 (12) | en posiciones: $100.00 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 31 colocadas, 3 llenadas, 0 que solo se habrian llenado en la lectura optimista, 16 expiradas, 0 sin dato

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

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 88 | sin dato: 0 | abiertas: 401 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 43 | 15 | 99.39c | 100.00% | +0.61 pts | +0.32 a +0.91 | 0 |
| cripto_cierre | optimista | 5 | 3 | 98.78c | 100.00% | +1.22 pts | +0.79 a +1.65 | 0 |
| cripto_cierre | conservadora | 4 | 3 | 98.52c | 100.00% | +1.48 pts | +0.66 a +2.29 | 0 |
| deportes_previo | todas | 42 | 18 | 97.95c | 100.00% | +2.05 pts | +1.67 a +2.44 | 0 |
| deportes_previo | optimista | 7 | 6 | 97.87c | 100.00% | +2.13 pts | +1.43 a +2.83 | 0 |
| deportes_previo | conservadora | 6 | 6 | 97.70c | 100.00% | +2.30 pts | +1.67 a +2.93 | 0 |
| otros_cierre | todas | 1 | 1 | 98.60c | 100.00% | +1.40 pts | - | 0 |
| post_fin_95_97 | todas | 2 | 1 | 95.00c | 100.00% | +5.00 pts | - | 0 |
| TOTAL | todas | 88 | 35 | 98.59c | 100.00% | +1.41 pts | +1.00 a +1.82 | 0 |
| TOTAL | optimista | 12 | 9 | 98.25c | 100.00% | +1.75 pts | +1.25 a +2.25 | 0 |
| TOTAL | conservadora | 10 | 9 | 98.03c | 100.00% | +1.97 pts | +1.46 a +2.48 | 0 |

## Veredicto

El periodo sigue abierto (0.7 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.75 pts (IC95 +1.25 a +2.25; n=12, 9 eventos, 0 perdidas)
- Conservadora: +1.97 pts (IC95 +1.46 a +2.48; n=10, 9 eventos, 0 perdidas)
