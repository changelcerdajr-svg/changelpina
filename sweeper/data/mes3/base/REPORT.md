# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 0.4 de 28 | corridas: 12
- Dias efectivos (con datos para ver llenados): 0.4 de 0.4
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 20 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 12 corridas
- Capital inicial: $1,000.00 | valor actual: $999.33 | P&L: $-0.67 (-0.07%)
- Efectivo libre: $203.31 | en ordenes abiertas: $646.69 (13) | en posiciones: $150.00 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 19 colocadas, 3 llenadas, 0 que solo se habrian llenado en la lectura optimista, 3 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

Todavia no hay operaciones cerradas.

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.00 | 96.2c | 98.5c | post_fin_95_97 |  | Will the highest temperature in Dallas be between 72°F and 73°F on December 26? |
| $50.00 | 96.7c | 93.1c | post_fin_95_97 |  | Will the highest temperature in Austin be between 72°F and 73°F on December 26? |
| $50.00 | 99.0c | 99.0c | deportes_previo |  | Standard Liege vs. Union Saint-Gilloise: O/U 7.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 2 | sin dato: 0 | abiertas: 366 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| deportes_previo | todas | 2 | 1 | 97.85c | 100.00% | +2.15 pts | - | 0 |
| TOTAL | todas | 2 | 1 | 97.85c | 100.00% | +2.15 pts | - | 0 |

## Veredicto

El periodo sigue abierto (0.4 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: sin filas
- Conservadora: sin filas
