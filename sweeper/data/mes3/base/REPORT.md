# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 5.3 de 28 | corridas: 146
- Dias efectivos (con datos para ver llenados): 5.3 de 5.3
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 215 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 146 corridas
- Capital inicial: $1,000.00 | valor actual: $979.69 | P&L: $-20.31 (-2.03%)
- Efectivo libre: $217.62 | en ordenes abiertas: $658.19 (13) | en posiciones: $154.33 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 169 colocadas, 29 llenadas, 2 que solo se habrian llenado en la lectura optimista, 127 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 3 | 99.40c | 100.00% | 43.8-100.0% | +0.60 pts | $+0.92 | 0.21 |
| deportes_previo | 17 | 97.99c | 100.00% | 81.6-100.0% | +2.01 pts | $+17.68 | 0.25 |
| post_fin_95_97 | 6 | 96.33c | 100.00% | 61.0-100.0% | +3.67 pts | $+11.55 | 0.62 |
| TOTAL | 26 | 97.77c | 100.00% | 87.1-100.0% | +2.23 pts | $+30.14 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.48 | 95.3c | 94.2c | post_fin_95_97 |  | Will the highest temperature in Seattle be between 50°F and 51°F on December 31? |
| $51.48 | 96.9c | 1.7c | post_fin_95_97 |  | Will the highest temperature in New York City be between 48°F and 49°F on Decemb |
| $51.38 | 97.2c | 98.6c | deportes_previo |  | Tennessee Volunteers vs. Texas A&M Aggies (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 2126 | sin dato: 0 | abiertas: 2839 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 829 | 249 | 98.96c | 99.40% | +0.44 pts | -0.16 a +1.04 | 5 |
| cripto_cierre | optimista | 199 | 81 | 98.56c | 97.49% | -1.07 pts | -3.60 a +1.45 | 5 |
| cripto_cierre | conservadora | 176 | 80 | 98.46c | 97.16% | -1.30 pts | -4.16 a +1.55 | 5 |
| deportes_previo | todas | 1029 | 364 | 98.08c | 97.96% | -0.12 pts | -1.28 a +1.04 | 21 |
| deportes_previo | optimista | 52 | 45 | 98.02c | 98.08% | +0.06 pts | -3.72 a +3.84 | 1 |
| deportes_previo | conservadora | 49 | 44 | 97.97c | 97.96% | -0.01 pts | -4.02 a +4.00 | 1 |
| otros_cierre | todas | 226 | 86 | 98.78c | 100.00% | +1.22 pts | +1.09 a +1.34 | 0 |
| otros_cierre | optimista | 21 | 13 | 98.73c | 100.00% | +1.27 pts | +0.87 a +1.67 | 0 |
| otros_cierre | conservadora | 19 | 11 | 98.67c | 100.00% | +1.33 pts | +0.91 a +1.75 | 0 |
| post_fin_95_97 | todas | 42 | 30 | 96.00c | 100.00% | +4.00 pts | +3.76 a +4.24 | 0 |
| post_fin_95_97 | optimista | 12 | 11 | 96.10c | 100.00% | +3.90 pts | +3.48 a +4.32 | 0 |
| post_fin_95_97 | conservadora | 11 | 10 | 96.15c | 100.00% | +3.85 pts | +3.41 a +4.28 | 0 |
| TOTAL | todas | 2126 | 726 | 98.45c | 98.78% | +0.32 pts | -0.29 a +0.93 | 26 |
| TOTAL | optimista | 284 | 149 | 98.37c | 97.89% | -0.48 pts | -2.39 a +1.42 | 6 |
| TOTAL | conservadora | 255 | 144 | 98.28c | 97.65% | -0.64 pts | -2.75 a +1.48 | 6 |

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

El periodo sigue abierto (5.3 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.48 pts (IC95 -2.39 a +1.42; n=284, 149 eventos, 6 perdidas)
- Conservadora: -0.64 pts (IC95 -2.75 a +1.48; n=255, 144 eventos, 6 perdidas)
