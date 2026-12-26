# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 0.4 de 28 | corridas: 13
- Dias efectivos (con datos para ver llenados): 0.4 de 0.4
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 21 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 13 corridas
- Capital inicial: $1,000.00 | valor actual: $1,000.05 | P&L: $+0.05 (+0.00%)
- Efectivo libre: $203.81 | en ordenes abiertas: $696.69 (14) | en posiciones: $100.00 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 20 colocadas, 3 llenadas, 0 que solo se habrian llenado en la lectura optimista, 3 expiradas, 0 sin dato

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
| $50.00 | 96.2c | 98.9c | post_fin_95_97 |  | Will the highest temperature in Dallas be between 72°F and 73°F on December 26? |
| $50.00 | 96.7c | 93.1c | post_fin_95_97 |  | Will the highest temperature in Austin be between 72°F and 73°F on December 26? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 19 | sin dato: 0 | abiertas: 354 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| deportes_previo | todas | 19 | 4 | 98.65c | 100.00% | +1.35 pts | +1.14 a +1.56 | 0 |
| deportes_previo | optimista | 4 | 3 | 98.42c | 100.00% | +1.58 pts | +0.89 a +2.26 | 0 |
| deportes_previo | conservadora | 3 | 3 | 98.27c | 100.00% | +1.73 pts | +0.88 a +2.58 | 0 |
| TOTAL | todas | 19 | 4 | 98.65c | 100.00% | +1.35 pts | +1.14 a +1.56 | 0 |
| TOTAL | optimista | 4 | 3 | 98.42c | 100.00% | +1.58 pts | +0.89 a +2.26 | 0 |
| TOTAL | conservadora | 3 | 3 | 98.27c | 100.00% | +1.73 pts | +0.88 a +2.58 | 0 |

## Veredicto

El periodo sigue abierto (0.4 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.58 pts (IC95 +0.89 a +2.26; n=4, 3 eventos, 0 perdidas)
- Conservadora: +1.73 pts (IC95 +0.88 a +2.58; n=3, 3 eventos, 0 perdidas)
