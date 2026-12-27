# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 1.3 de 28 | corridas: 38
- Dias efectivos (con datos para ver llenados): 1.3 de 1.3
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 53 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 38 corridas
- Capital inicial: $1,000.00 | valor actual: $1,005.41 | P&L: $+5.41 (+0.54%)
- Efectivo libre: $201.10 | en ordenes abiertas: $754.00 (15) | en posiciones: $50.27 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 50 colocadas, 5 llenadas, 0 que solo se habrian llenado en la lectura optimista, 30 expiradas, 0 sin dato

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
| $50.27 | 98.0c | 98.1c | deportes_previo |  | Yellow-Red KV Mechelen vs. SV Zulte Waregem: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 362 | sin dato: 0 | abiertas: 392 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 183 | 55 | 99.24c | 100.00% | +0.76 pts | +0.63 a +0.89 | 0 |
| cripto_cierre | optimista | 30 | 13 | 98.81c | 100.00% | +1.19 pts | +0.95 a +1.42 | 0 |
| cripto_cierre | conservadora | 21 | 12 | 98.47c | 100.00% | +1.53 pts | +1.18 a +1.88 | 0 |
| deportes_previo | todas | 159 | 49 | 98.14c | 99.37% | +1.23 pts | +0.01 a +2.46 | 1 |
| deportes_previo | optimista | 14 | 12 | 97.81c | 100.00% | +2.19 pts | +1.72 a +2.67 | 0 |
| deportes_previo | conservadora | 12 | 12 | 97.59c | 100.00% | +2.41 pts | +1.94 a +2.88 | 0 |
| otros_cierre | todas | 9 | 5 | 98.83c | 100.00% | +1.17 pts | +0.51 a +1.83 | 0 |
| post_fin_95_97 | todas | 11 | 6 | 96.05c | 100.00% | +3.95 pts | +3.30 a +4.59 | 0 |
| post_fin_95_97 | optimista | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| post_fin_95_97 | conservadora | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| TOTAL | todas | 362 | 114 | 98.65c | 99.72% | +1.07 pts | +0.53 a +1.62 | 1 |
| TOTAL | optimista | 48 | 28 | 98.33c | 100.00% | +1.67 pts | +1.34 a +2.00 | 0 |
| TOTAL | conservadora | 37 | 27 | 97.98c | 100.00% | +2.02 pts | +1.68 a +2.36 | 0 |

Peores casos del registro sombra:

- 97.3c -> pago 0.0 | deportes_previo | Spread: CD Santa Clara (-3.5)

## Veredicto

El periodo sigue abierto (1.3 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.67 pts (IC95 +1.34 a +2.00; n=48, 28 eventos, 0 perdidas)
- Conservadora: +2.02 pts (IC95 +1.68 a +2.36; n=37, 27 eventos, 0 perdidas)
