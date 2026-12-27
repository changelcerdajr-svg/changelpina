# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 1.4 de 28 | corridas: 40
- Dias efectivos (con datos para ver llenados): 1.4 de 1.4
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 55 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 40 corridas
- Capital inicial: $1,000.00 | valor actual: $1,006.39 | P&L: $+6.39 (+0.64%)
- Efectivo libre: $202.07 | en ordenes abiertas: $804.32 (16) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 51 colocadas, 5 llenadas, 0 que solo se habrian llenado en la lectura optimista, 30 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| deportes_previo | 3 | 98.23c | 100.00% | 43.8-100.0% | +1.77 pts | $+2.71 | 0.21 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 5 | 97.52c | 100.00% | 56.6-100.0% | +2.48 pts | $+6.39 | 0.36 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 395 | sin dato: 0 | abiertas: 370 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 186 | 58 | 99.22c | 100.00% | +0.78 pts | +0.65 a +0.92 | 0 |
| cripto_cierre | optimista | 31 | 14 | 98.76c | 100.00% | +1.24 pts | +1.00 a +1.48 | 0 |
| cripto_cierre | conservadora | 22 | 13 | 98.41c | 100.00% | +1.59 pts | +1.25 a +1.92 | 0 |
| deportes_previo | todas | 189 | 57 | 98.19c | 99.47% | +1.28 pts | +0.25 a +2.31 | 1 |
| deportes_previo | optimista | 16 | 14 | 97.82c | 100.00% | +2.18 pts | +1.73 a +2.62 | 0 |
| deportes_previo | conservadora | 14 | 14 | 97.64c | 100.00% | +2.36 pts | +1.90 a +2.81 | 0 |
| otros_cierre | todas | 9 | 5 | 98.83c | 100.00% | +1.17 pts | +0.51 a +1.83 | 0 |
| post_fin_95_97 | todas | 11 | 6 | 96.05c | 100.00% | +3.95 pts | +3.30 a +4.59 | 0 |
| post_fin_95_97 | optimista | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| post_fin_95_97 | conservadora | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| TOTAL | todas | 395 | 125 | 98.63c | 99.75% | +1.12 pts | +0.61 a +1.62 | 1 |
| TOTAL | optimista | 51 | 31 | 98.29c | 100.00% | +1.71 pts | +1.38 a +2.03 | 0 |
| TOTAL | conservadora | 40 | 30 | 97.96c | 100.00% | +2.04 pts | +1.72 a +2.36 | 0 |

Peores casos del registro sombra:

- 97.3c -> pago 0.0 | deportes_previo | Spread: CD Santa Clara (-3.5)

## Veredicto

El periodo sigue abierto (1.4 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.71 pts (IC95 +1.38 a +2.03; n=51, 31 eventos, 0 perdidas)
- Conservadora: +2.04 pts (IC95 +1.72 a +2.36; n=40, 30 eventos, 0 perdidas)
