# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 2.7 de 28 | corridas: 74
- Dias efectivos (con datos para ver llenados): 2.7 de 2.7
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 81 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 74 corridas
- Capital inicial: $1,000.00 | valor actual: $1,016.81 | P&L: $+16.81 (+1.68%)
- Efectivo libre: $302.28 | en ordenes abiertas: $508.39 (10) | en posiciones: $202.72 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 93 colocadas, 17 llenadas, 2 que solo se habrian llenado en la lectura optimista, 66 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 10 | 98.24c | 100.00% | 72.2-100.0% | +1.76 pts | $+9.04 | 0.21 |
| post_fin_95_97 | 2 | 96.45c | 100.00% | 34.2-100.0% | +3.55 pts | $+3.68 | 0.58 |
| TOTAL | 13 | 98.00c | 100.00% | 77.2-100.0% | +2.00 pts | $+13.38 | 0.26 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.53 | 95.1c | 99.0c | post_fin_95_97 |  | Will the highest temperature in Seattle be 58°F or higher on December 28? |
| $50.53 | 96.9c | 99.6c | post_fin_95_97 |  | Will the highest temperature in New York City be between 50°F and 51°F on Decemb |
| $50.82 | 97.6c | 97.6c | deportes_previo |  | Melbourne Victory FC vs. Wellington Phoenix FC: O/U 6.5 |
| $50.83 | 97.4c | 97.4c | deportes_previo |  | Sharjah FC vs. Al-Nasr Dubai CSC: O/U 6.5 |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 920 | sin dato: 0 | abiertas: 480 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 437 | 121 | 98.99c | 99.54% | +0.55 pts | -0.09 a +1.19 | 2 |
| cripto_cierre | optimista | 100 | 41 | 98.53c | 98.00% | -0.53 pts | -3.38 a +2.31 | 2 |
| cripto_cierre | conservadora | 86 | 40 | 98.37c | 97.67% | -0.70 pts | -4.00 a +2.61 | 2 |
| deportes_previo | todas | 374 | 142 | 98.08c | 97.59% | -0.49 pts | -2.96 a +1.98 | 9 |
| deportes_previo | optimista | 29 | 26 | 98.18c | 100.00% | +1.82 pts | +1.50 a +2.15 | 0 |
| deportes_previo | conservadora | 27 | 26 | 98.11c | 100.00% | +1.89 pts | +1.54 a +2.24 | 0 |
| otros_cierre | todas | 89 | 27 | 98.90c | 100.00% | +1.10 pts | +0.89 a +1.31 | 0 |
| otros_cierre | optimista | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| otros_cierre | conservadora | 11 | 5 | 98.31c | 100.00% | +1.69 pts | +1.27 a +2.11 | 0 |
| post_fin_95_97 | todas | 20 | 14 | 96.06c | 100.00% | +3.94 pts | +3.57 a +4.31 | 0 |
| post_fin_95_97 | optimista | 7 | 6 | 96.14c | 100.00% | +3.86 pts | +3.35 a +4.37 | 0 |
| post_fin_95_97 | conservadora | 6 | 5 | 96.25c | 100.00% | +3.75 pts | +3.22 a +4.28 | 0 |
| TOTAL | todas | 920 | 302 | 98.55c | 98.80% | +0.26 pts | -0.80 a +1.31 | 11 |
| TOTAL | optimista | 147 | 77 | 98.33c | 98.64% | +0.31 pts | -1.59 a +2.21 | 2 |
| TOTAL | conservadora | 130 | 75 | 98.21c | 98.46% | +0.25 pts | -1.90 a +2.40 | 2 |

Peores casos del registro sombra:

- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.8c -> pago 0.0 | deportes_previo | Spread: Kidderminster Harriers FC (-3.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Spurs (-31.5)
- 97.4c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET
- 97.4c -> pago 0.0 | deportes_previo | Tamworth FC vs. Kidderminster Harriers FC: O/U 6.5
- 97.3c -> pago 0.0 | deportes_previo | Spread: CD Santa Clara (-3.5)
- 97.1c -> pago 0.0 | deportes_previo | Hampton & Richmond Borough vs. Hemel Hempstead Town: O/U 6.5

## Veredicto

El periodo sigue abierto (2.7 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.31 pts (IC95 -1.59 a +2.21; n=147, 77 eventos, 2 perdidas)
- Conservadora: +0.25 pts (IC95 -1.90 a +2.40; n=130, 75 eventos, 2 perdidas)
