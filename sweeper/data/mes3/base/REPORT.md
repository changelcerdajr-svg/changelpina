# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 5.2 de 28 | corridas: 144
- Dias efectivos (con datos para ver llenados): 5.2 de 5.2
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 208 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 144 corridas
- Capital inicial: $1,000.00 | valor actual: $1,028.56 | P&L: $+28.56 (+2.86%)
- Efectivo libre: $206.77 | en ordenes abiertas: $617.02 (12) | en posiciones: $205.73 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 161 colocadas, 29 llenadas, 2 que solo se habrian llenado en la lectura optimista, 120 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 3 | 99.40c | 100.00% | 43.8-100.0% | +0.60 pts | $+0.92 | 0.21 |
| deportes_previo | 16 | 97.94c | 100.00% | 80.6-100.0% | +2.06 pts | $+17.05 | 0.25 |
| post_fin_95_97 | 6 | 96.33c | 100.00% | 61.0-100.0% | +3.67 pts | $+11.55 | 0.62 |
| TOTAL | 25 | 97.73c | 100.00% | 86.7-100.0% | +2.27 pts | $+29.52 | 0.34 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.48 | 95.3c | 92.9c | post_fin_95_97 |  | Will the highest temperature in Seattle be between 50°F and 51°F on December 31? |
| $51.48 | 96.9c | 96.9c | post_fin_95_97 |  | Will the highest temperature in New York City be between 48°F and 49°F on Decemb |
| $51.40 | 98.8c | 100.0c | deportes_previo |  | Louisville Cardinals vs. Boston College Eagles (W) |
| $51.38 | 97.2c | 96.7c | deportes_previo |  | Tennessee Volunteers vs. Texas A&M Aggies (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 2086 | sin dato: 0 | abiertas: 2836 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 826 | 246 | 98.96c | 99.39% | +0.44 pts | -0.16 a +1.04 | 5 |
| cripto_cierre | optimista | 199 | 81 | 98.56c | 97.49% | -1.07 pts | -3.60 a +1.45 | 5 |
| cripto_cierre | conservadora | 176 | 80 | 98.46c | 97.16% | -1.30 pts | -4.16 a +1.55 | 5 |
| deportes_previo | todas | 1010 | 355 | 98.07c | 97.92% | -0.15 pts | -1.33 a +1.03 | 21 |
| deportes_previo | optimista | 51 | 44 | 98.03c | 98.04% | +0.01 pts | -3.85 a +3.86 | 1 |
| deportes_previo | conservadora | 48 | 43 | 97.98c | 97.92% | -0.06 pts | -4.16 a +4.03 | 1 |
| otros_cierre | todas | 208 | 80 | 98.74c | 100.00% | +1.26 pts | +1.13 a +1.39 | 0 |
| otros_cierre | optimista | 20 | 12 | 98.67c | 100.00% | +1.33 pts | +0.93 a +1.72 | 0 |
| otros_cierre | conservadora | 19 | 11 | 98.67c | 100.00% | +1.33 pts | +0.91 a +1.75 | 0 |
| post_fin_95_97 | todas | 42 | 30 | 96.00c | 100.00% | +4.00 pts | +3.76 a +4.24 | 0 |
| post_fin_95_97 | optimista | 12 | 11 | 96.10c | 100.00% | +3.90 pts | +3.48 a +4.32 | 0 |
| post_fin_95_97 | conservadora | 11 | 10 | 96.15c | 100.00% | +3.85 pts | +3.41 a +4.28 | 0 |
| TOTAL | todas | 2086 | 708 | 98.45c | 98.75% | +0.31 pts | -0.31 a +0.93 | 26 |
| TOTAL | optimista | 282 | 147 | 98.37c | 97.87% | -0.50 pts | -2.41 a +1.42 | 6 |
| TOTAL | conservadora | 254 | 143 | 98.29c | 97.64% | -0.65 pts | -2.77 a +1.48 | 6 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.7c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $50,000 on December 30?
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.9c -> pago 0.0 | deportes_previo | Central Coast Mariners FC vs. Melbourne City FC: O/U 6.5
- 97.8c -> pago 0.0 | deportes_previo | Spread: Kidderminster Harriers FC (-3.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.7c -> pago 0.0 | deportes_previo | Spread: Sheffield Wednesday FC (-3.5)
- 97.6c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $51,000 on December 30?

## Veredicto

El periodo sigue abierto (5.2 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.50 pts (IC95 -2.41 a +1.42; n=282, 147 eventos, 6 perdidas)
- Conservadora: -0.65 pts (IC95 -2.77 a +1.48; n=254, 143 eventos, 6 perdidas)
