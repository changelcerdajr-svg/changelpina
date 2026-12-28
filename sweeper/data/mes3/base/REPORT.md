# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 1.7 de 28 | corridas: 47
- Dias efectivos (con datos para ver llenados): 1.7 de 1.7
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 56 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 47 corridas
- Capital inicial: $1,000.00 | valor actual: $1,007.05 | P&L: $+7.05 (+0.71%)
- Efectivo libre: $403.19 | en ordenes abiertas: $503.23 (10) | en posiciones: $100.64 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 63 colocadas, 8 llenadas, 2 que solo se habrian llenado en la lectura optimista, 45 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 3 | 98.23c | 100.00% | 43.8-100.0% | +1.77 pts | $+2.71 | 0.21 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 6 | 97.72c | 100.00% | 61.0-100.0% | +2.28 pts | $+7.05 | 0.31 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.32 | 97.5c | 97.5c | deportes_previo |  | Sydney FC vs. Macarthur FC: O/U 6.5 |
| $50.32 | 98.2c | 98.2c | deportes_previo |  | Spread: Arema FC (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 461 | sin dato: 0 | abiertas: 368 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 206 | 75 | 99.20c | 100.00% | +0.80 pts | +0.68 a +0.92 | 0 |
| cripto_cierre | optimista | 33 | 16 | 98.76c | 100.00% | +1.24 pts | +1.01 a +1.47 | 0 |
| cripto_cierre | conservadora | 24 | 15 | 98.44c | 100.00% | +1.56 pts | +1.24 a +1.88 | 0 |
| deportes_previo | todas | 234 | 73 | 98.09c | 97.44% | -0.66 pts | -4.17 a +2.85 | 6 |
| deportes_previo | optimista | 19 | 17 | 97.91c | 100.00% | +2.09 pts | +1.69 a +2.48 | 0 |
| deportes_previo | conservadora | 17 | 17 | 97.77c | 100.00% | +2.23 pts | +1.82 a +2.64 | 0 |
| otros_cierre | todas | 10 | 6 | 98.81c | 100.00% | +1.19 pts | +0.62 a +1.76 | 0 |
| post_fin_95_97 | todas | 11 | 6 | 96.05c | 100.00% | +3.95 pts | +3.30 a +4.59 | 0 |
| post_fin_95_97 | optimista | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| post_fin_95_97 | conservadora | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| TOTAL | todas | 461 | 159 | 98.55c | 98.70% | +0.14 pts | -1.64 a +1.93 | 6 |
| TOTAL | optimista | 56 | 36 | 98.31c | 100.00% | +1.69 pts | +1.39 a +1.98 | 0 |
| TOTAL | conservadora | 45 | 35 | 98.02c | 100.00% | +1.98 pts | +1.69 a +2.27 | 0 |

Peores casos del registro sombra:

- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Spurs (-31.5)
- 97.3c -> pago 0.0 | deportes_previo | Spread: CD Santa Clara (-3.5)
- 97.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-8.5)

## Veredicto

El periodo sigue abierto (1.7 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.69 pts (IC95 +1.39 a +1.98; n=56, 36 eventos, 0 perdidas)
- Conservadora: +1.98 pts (IC95 +1.69 a +2.27; n=45, 35 eventos, 0 perdidas)
