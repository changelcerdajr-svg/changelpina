# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 1.5 de 28 | corridas: 42
- Dias efectivos (con datos para ver llenados): 1.5 de 1.5
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 56 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 42 corridas
- Capital inicial: $1,000.00 | valor actual: $1,006.39 | P&L: $+6.39 (+0.64%)
- Efectivo libre: $403.06 | en ordenes abiertas: $603.33 (12) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 52 colocadas, 5 llenadas, 1 que solo se habrian llenado en la lectura optimista, 35 expiradas, 0 sin dato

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

- Resueltas: 410 | sin dato: 0 | abiertas: 371 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 187 | 59 | 99.22c | 100.00% | +0.78 pts | +0.65 a +0.92 | 0 |
| cripto_cierre | optimista | 31 | 14 | 98.76c | 100.00% | +1.24 pts | +1.00 a +1.48 | 0 |
| cripto_cierre | conservadora | 22 | 13 | 98.41c | 100.00% | +1.59 pts | +1.25 a +1.92 | 0 |
| deportes_previo | todas | 203 | 60 | 98.17c | 97.54% | -0.63 pts | -4.57 a +3.30 | 5 |
| deportes_previo | optimista | 17 | 15 | 97.89c | 100.00% | +2.11 pts | +1.67 a +2.54 | 0 |
| deportes_previo | conservadora | 15 | 15 | 97.73c | 100.00% | +2.27 pts | +1.81 a +2.72 | 0 |
| otros_cierre | todas | 9 | 5 | 98.83c | 100.00% | +1.17 pts | +0.51 a +1.83 | 0 |
| post_fin_95_97 | todas | 11 | 6 | 96.05c | 100.00% | +3.95 pts | +3.30 a +4.59 | 0 |
| post_fin_95_97 | optimista | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| post_fin_95_97 | conservadora | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| TOTAL | todas | 410 | 129 | 98.61c | 98.78% | +0.17 pts | -1.77 a +2.12 | 5 |
| TOTAL | optimista | 52 | 32 | 98.31c | 100.00% | +1.69 pts | +1.37 a +2.01 | 0 |
| TOTAL | conservadora | 41 | 31 | 97.98c | 100.00% | +2.02 pts | +1.70 a +2.33 | 0 |

Peores casos del registro sombra:

- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)
- 97.3c -> pago 0.0 | deportes_previo | Spread: CD Santa Clara (-3.5)
- 97.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-8.5)

## Veredicto

El periodo sigue abierto (1.5 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.69 pts (IC95 +1.37 a +2.01; n=52, 32 eventos, 0 perdidas)
- Conservadora: +2.02 pts (IC95 +1.70 a +2.33; n=41, 31 eventos, 0 perdidas)
