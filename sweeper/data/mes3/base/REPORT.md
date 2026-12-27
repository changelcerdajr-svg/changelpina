# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 0.8 de 28 | corridas: 23
- Dias efectivos (con datos para ver llenados): 0.8 de 0.8
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 31 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 23 corridas
- Capital inicial: $1,000.00 | valor actual: $1,003.83 | P&L: $+3.83 (+0.38%)
- Efectivo libre: $404.10 | en ordenes abiertas: $550.08 (11) | en posiciones: $50.00 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 31 colocadas, 4 llenadas, 0 que solo se habrian llenado en la lectura optimista, 16 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| deportes_previo | 1 | 99.00c | 100.00% | 20.7-100.0% | +1.00 pts | $+0.51 | 0.14 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 3 | 97.30c | 100.00% | 43.8-100.0% | +2.70 pts | $+4.19 | 0.43 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.00 | 97.7c | 97.0c | deportes_previo |  | Melbourne City FC vs. Auckland FC: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 146 | sin dato: 0 | abiertas: 375 | abiertas mas de 7 dias despues de su fecha de fin: 0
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
| otros_cierre | todas | 3 | 3 | 99.17c | 100.00% | +0.83 pts | +0.25 a +1.41 | 0 |
| post_fin_95_97 | todas | 7 | 4 | 95.91c | 100.00% | +4.09 pts | +3.34 a +4.83 | 0 |
| post_fin_95_97 | optimista | 3 | 2 | 96.43c | 100.00% | +3.57 pts | +3.26 a +3.87 | 0 |
| post_fin_95_97 | conservadora | 3 | 2 | 96.43c | 100.00% | +3.57 pts | +3.26 a +3.87 | 0 |
| TOTAL | todas | 146 | 49 | 98.62c | 100.00% | +1.38 pts | +1.06 a +1.69 | 0 |
| TOTAL | optimista | 20 | 13 | 98.21c | 100.00% | +1.79 pts | +1.16 a +2.42 | 0 |
| TOTAL | conservadora | 16 | 13 | 97.89c | 100.00% | +2.11 pts | +1.52 a +2.69 | 0 |

## Veredicto

El periodo sigue abierto (0.8 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.79 pts (IC95 +1.16 a +2.42; n=20, 13 eventos, 0 perdidas)
- Conservadora: +2.11 pts (IC95 +1.52 a +2.69; n=16, 13 eventos, 0 perdidas)
