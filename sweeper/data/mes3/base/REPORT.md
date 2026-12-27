# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 0.6 de 28 | corridas: 18
- Dias efectivos (con datos para ver llenados): 0.6 de 0.6
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 26 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 18 corridas
- Capital inicial: $1,000.00 | valor actual: $1,000.15 | P&L: $+0.15 (+0.02%)
- Efectivo libre: $301.26 | en ordenes abiertas: $599.24 (12) | en posiciones: $100.00 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 29 colocadas, 3 llenadas, 0 que solo se habrian llenado en la lectura optimista, 14 expiradas, 0 sin dato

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

- Resueltas: 66 | sin dato: 0 | abiertas: 336 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 32 | 12 | 99.65c | 100.00% | +0.35 pts | +0.20 a +0.50 | 0 |
| cripto_cierre | optimista | 3 | 2 | 99.37c | 100.00% | +0.63 pts | +0.46 a +0.81 | 0 |
| cripto_cierre | conservadora | 2 | 2 | 99.15c | 100.00% | +0.85 pts | +0.16 a +1.54 | 0 |
| deportes_previo | todas | 33 | 14 | 98.12c | 100.00% | +1.88 pts | +1.49 a +2.28 | 0 |
| deportes_previo | optimista | 5 | 4 | 98.16c | 100.00% | +1.84 pts | +1.05 a +2.63 | 0 |
| deportes_previo | conservadora | 4 | 4 | 97.97c | 100.00% | +2.03 pts | +1.20 a +2.85 | 0 |
| otros_cierre | todas | 1 | 1 | 98.60c | 100.00% | +1.40 pts | - | 0 |
| TOTAL | todas | 66 | 27 | 98.87c | 100.00% | +1.13 pts | +0.73 a +1.53 | 0 |
| TOTAL | optimista | 8 | 6 | 98.61c | 100.00% | +1.39 pts | +0.71 a +2.06 | 0 |
| TOTAL | conservadora | 6 | 6 | 98.37c | 100.00% | +1.63 pts | +0.90 a +2.37 | 0 |

## Veredicto

El periodo sigue abierto (0.6 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.39 pts (IC95 +0.71 a +2.06; n=8, 6 eventos, 0 perdidas)
- Conservadora: +1.63 pts (IC95 +0.90 a +2.37; n=6, 6 eventos, 0 perdidas)
