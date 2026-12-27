# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 0.9 de 28 | corridas: 27
- Dias efectivos (con datos para ver llenados): 0.9 de 0.9
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 35 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 27 corridas
- Capital inicial: $1,000.00 | valor actual: $1,005.36 | P&L: $+5.36 (+0.54%)
- Efectivo libre: $404.75 | en ordenes abiertas: $600.61 (12) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 33 colocadas, 4 llenadas, 0 que solo se habrian llenado en la lectura optimista, 17 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| deportes_previo | 2 | 98.35c | 100.00% | 34.2-100.0% | +1.65 pts | $+1.68 | 0.16 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 4 | 97.40c | 100.00% | 51.0-100.0% | +2.60 pts | $+5.36 | 0.37 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 165 | sin dato: 0 | abiertas: 399 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 100 | 33 | 99.24c | 100.00% | +0.76 pts | +0.57 a +0.94 | 0 |
| cripto_cierre | optimista | 12 | 6 | 98.67c | 100.00% | +1.33 pts | +0.99 a +1.67 | 0 |
| cripto_cierre | conservadora | 9 | 6 | 98.33c | 100.00% | +1.67 pts | +1.13 a +2.20 | 0 |
| deportes_previo | todas | 52 | 22 | 97.92c | 100.00% | +2.08 pts | +1.73 a +2.43 | 0 |
| deportes_previo | optimista | 7 | 6 | 97.87c | 100.00% | +2.13 pts | +1.43 a +2.83 | 0 |
| deportes_previo | conservadora | 6 | 6 | 97.70c | 100.00% | +2.30 pts | +1.67 a +2.93 | 0 |
| otros_cierre | todas | 3 | 3 | 99.17c | 100.00% | +0.83 pts | +0.25 a +1.41 | 0 |
| post_fin_95_97 | todas | 10 | 5 | 96.16c | 100.00% | +3.84 pts | +3.17 a +4.51 | 0 |
| post_fin_95_97 | optimista | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| post_fin_95_97 | conservadora | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| TOTAL | todas | 165 | 63 | 98.64c | 100.00% | +1.36 pts | +1.08 a +1.64 | 0 |
| TOTAL | optimista | 23 | 15 | 98.06c | 100.00% | +1.94 pts | +1.41 a +2.48 | 0 |
| TOTAL | conservadora | 19 | 15 | 97.76c | 100.00% | +2.24 pts | +1.76 a +2.72 | 0 |

## Veredicto

El periodo sigue abierto (0.9 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +1.94 pts (IC95 +1.41 a +2.48; n=23, 15 eventos, 0 perdidas)
- Conservadora: +2.24 pts (IC95 +1.76 a +2.72; n=19, 15 eventos, 0 perdidas)
