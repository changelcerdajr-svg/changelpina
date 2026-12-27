# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 1.0 de 28 | corridas: 30
- Dias efectivos (con datos para ver llenados): 1.0 de 1.0
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 38 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 30 corridas
- Capital inicial: $1,000.00 | valor actual: $1,005.36 | P&L: $+5.36 (+0.54%)
- Efectivo libre: $402.15 | en ordenes abiertas: $552.95 (11) | en posiciones: $50.27 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 43 colocadas, 5 llenadas, 0 que solo se habrian llenado en la lectura optimista, 27 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| deportes_previo | 2 | 98.35c | 100.00% | 34.2-100.0% | +1.65 pts | $+1.68 | 0.16 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 4 | 97.40c | 100.00% | 51.0-100.0% | +2.60 pts | $+5.36 | 0.37 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.27 | 98.0c | 98.0c | deportes_previo |  | Yellow-Red KV Mechelen vs. SV Zulte Waregem: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 196 | sin dato: 0 | abiertas: 400 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 111 | 43 | 99.19c | 100.00% | +0.81 pts | +0.63 a +0.99 | 0 |
| cripto_cierre | optimista | 13 | 6 | 98.61c | 100.00% | +1.39 pts | +1.07 a +1.71 | 0 |
| cripto_cierre | conservadora | 10 | 6 | 98.29c | 100.00% | +1.71 pts | +1.21 a +2.21 | 0 |
| deportes_previo | todas | 71 | 28 | 98.01c | 100.00% | +1.99 pts | +1.69 a +2.29 | 0 |
| deportes_previo | optimista | 8 | 7 | 97.76c | 100.00% | +2.24 pts | +1.58 a +2.90 | 0 |
| deportes_previo | conservadora | 7 | 7 | 97.60c | 100.00% | +2.40 pts | +1.83 a +2.97 | 0 |
| otros_cierre | todas | 3 | 3 | 99.17c | 100.00% | +0.83 pts | +0.25 a +1.41 | 0 |
| post_fin_95_97 | todas | 11 | 6 | 96.05c | 100.00% | +3.95 pts | +3.30 a +4.59 | 0 |
| post_fin_95_97 | optimista | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| post_fin_95_97 | conservadora | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| TOTAL | todas | 196 | 79 | 98.59c | 100.00% | +1.41 pts | +1.16 a +1.67 | 0 |
| TOTAL | optimista | 25 | 16 | 98.01c | 100.00% | +1.99 pts | +1.49 a +2.49 | 0 |
| TOTAL | conservadora | 21 | 16 | 97.73c | 100.00% | +2.27 pts | +1.83 a +2.72 | 0 |

## Veredicto

El periodo sigue abierto (1.0 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.99 pts (IC95 +1.49 a +2.49; n=25, 16 eventos, 0 perdidas)
- Conservadora: +2.27 pts (IC95 +1.83 a +2.72; n=21, 16 eventos, 0 perdidas)
