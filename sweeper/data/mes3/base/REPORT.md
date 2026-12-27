# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 1.2 de 28 | corridas: 34
- Dias efectivos (con datos para ver llenados): 1.2 de 1.2
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 48 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 34 corridas
- Capital inicial: $1,000.00 | valor actual: $1,005.29 | P&L: $+5.29 (+0.53%)
- Efectivo libre: $201.10 | en ordenes abiertas: $753.99 (15) | en posiciones: $50.27 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 48 colocadas, 5 llenadas, 0 que solo se habrian llenado en la lectura optimista, 28 expiradas, 0 sin dato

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

- Resueltas: 252 | sin dato: 0 | abiertas: 478 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 115 | 44 | 99.17c | 100.00% | +0.83 pts | +0.64 a +1.01 | 0 |
| cripto_cierre | optimista | 14 | 6 | 98.62c | 100.00% | +1.38 pts | +1.09 a +1.67 | 0 |
| cripto_cierre | conservadora | 11 | 6 | 98.34c | 100.00% | +1.66 pts | +1.23 a +2.10 | 0 |
| deportes_previo | todas | 123 | 43 | 98.10c | 100.00% | +1.90 pts | +1.72 a +2.08 | 0 |
| deportes_previo | optimista | 12 | 10 | 97.74c | 100.00% | +2.26 pts | +1.78 a +2.74 | 0 |
| deportes_previo | conservadora | 10 | 10 | 97.47c | 100.00% | +2.53 pts | +2.12 a +2.94 | 0 |
| otros_cierre | todas | 3 | 3 | 99.17c | 100.00% | +0.83 pts | +0.25 a +1.41 | 0 |
| post_fin_95_97 | todas | 11 | 6 | 96.05c | 100.00% | +3.95 pts | +3.30 a +4.59 | 0 |
| post_fin_95_97 | optimista | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| post_fin_95_97 | conservadora | 4 | 3 | 96.55c | 100.00% | +3.45 pts | +3.15 a +3.75 | 0 |
| TOTAL | todas | 252 | 95 | 98.51c | 100.00% | +1.49 pts | +1.28 a +1.70 | 0 |
| TOTAL | optimista | 30 | 19 | 97.99c | 100.00% | +2.01 pts | +1.55 a +2.46 | 0 |
| TOTAL | conservadora | 25 | 19 | 97.70c | 100.00% | +2.30 pts | +1.88 a +2.71 | 0 |

## Veredicto

El periodo sigue abierto (1.2 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +2.01 pts (IC95 +1.55 a +2.46; n=30, 19 eventos, 0 perdidas)
- Conservadora: +2.30 pts (IC95 +1.88 a +2.71; n=25, 19 eventos, 0 perdidas)
