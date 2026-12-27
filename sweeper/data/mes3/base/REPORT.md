# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 1.1 de 28 | corridas: 32
- Dias efectivos (con datos para ver llenados): 1.1 de 1.1
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 43 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 32 corridas
- Capital inicial: $1,000.00 | valor actual: $1,005.29 | P&L: $+5.29 (+0.53%)
- Efectivo libre: $251.35 | en ordenes abiertas: $703.74 (14) | en posiciones: $50.27 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 46 colocadas, 5 llenadas, 0 que solo se habrian llenado en la lectura optimista, 27 expiradas, 0 sin dato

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
| $50.27 | 98.0c | 97.9c | deportes_previo |  | Yellow-Red KV Mechelen vs. SV Zulte Waregem: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 207 | sin dato: 0 | abiertas: 437 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 111 | 43 | 99.19c | 100.00% | +0.81 pts | +0.63 a +0.99 | 0 |
| cripto_cierre | optimista | 13 | 6 | 98.61c | 100.00% | +1.39 pts | +1.07 a +1.71 | 0 |
| cripto_cierre | conservadora | 10 | 6 | 98.29c | 100.00% | +1.71 pts | +1.21 a +2.21 | 0 |
| deportes_previo | todas | 82 | 33 | 98.02c | 100.00% | +1.98 pts | +1.71 a +2.25 | 0 |
| deportes_previo | optimista | 10 | 9 | 97.65c | 100.00% | +2.35 pts | +1.79 a +2.91 | 0 |
| deportes_previo | conservadora | 9 | 9 | 97.51c | 100.00% | +2.49 pts | +2.04 a +2.94 | 0 |
| otros_cierre | todas | 3 | 3 | 99.17c | 100.00% | +0.83 pts | +0.25 a +1.41 | 0 |
| post_fin_95_97 | todas | 11 | 6 | 96.05c | 100.00% | +3.95 pts | +3.30 a +4.59 | 0 |
| post_fin_95_97 | optimista | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| post_fin_95_97 | conservadora | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| TOTAL | todas | 207 | 84 | 98.56c | 100.00% | +1.44 pts | +1.19 a +1.68 | 0 |
| TOTAL | optimista | 27 | 18 | 97.95c | 100.00% | +2.05 pts | +1.57 a +2.54 | 0 |
| TOTAL | conservadora | 23 | 18 | 97.68c | 100.00% | +2.32 pts | +1.91 a +2.73 | 0 |

## Veredicto

El periodo sigue abierto (1.1 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +2.05 pts (IC95 +1.57 a +2.54; n=27, 18 eventos, 0 perdidas)
- Conservadora: +2.32 pts (IC95 +1.91 a +2.73; n=23, 18 eventos, 0 perdidas)
