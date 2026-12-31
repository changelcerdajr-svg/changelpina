# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 4.6 de 28 | corridas: 126
- Dias efectivos (con datos para ver llenados): 4.6 de 4.6
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 172 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 126 corridas
- Capital inicial: $1,000.00 | valor actual: $1,023.54 | P&L: $+23.54 (+2.35%)
- Efectivo libre: $310.58 | en ordenes abiertas: $509.62 (10) | en posiciones: $203.89 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 141 colocadas, 24 llenadas, 2 que solo se habrian llenado en la lectura optimista, 107 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 98.70c | 100.00% | 20.7-100.0% | +1.30 pts | $+0.66 | 0.08 |
| deportes_previo | 15 | 98.00c | 100.00% | 79.6-100.0% | +2.00 pts | $+15.52 | 0.25 |
| post_fin_95_97 | 4 | 96.22c | 100.00% | 51.0-100.0% | +3.78 pts | $+7.90 | 0.62 |
| TOTAL | 20 | 97.68c | 100.00% | 83.9-100.0% | +2.32 pts | $+24.09 | 0.31 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.05 | 96.6c | 92.5c | post_fin_95_97 |  | Will the highest temperature in Chicago be between 36°F and 37°F on December 30? |
| $51.05 | 96.5c | 99.7c | post_fin_95_97 |  | Will the highest temperature in Houston be between 66°F and 67°F on December 30? |
| $50.89 | 99.7c | 99.6c | cripto_cierre |  | Will Bitcoin reach $54,000 on December 30? |
| $50.89 | 99.8c | 99.8c | cripto_cierre |  | Will Bitcoin reach $55,000 on December 30? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 1835 | sin dato: 0 | abiertas: 592 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 689 | 212 | 98.98c | 99.71% | +0.73 pts | +0.33 a +1.14 | 2 |
| cripto_cierre | optimista | 157 | 68 | 98.54c | 98.73% | +0.18 pts | -1.60 a +1.97 | 2 |
| cripto_cierre | conservadora | 139 | 67 | 98.42c | 98.56% | +0.14 pts | -1.88 a +2.16 | 2 |
| deportes_previo | todas | 934 | 321 | 98.10c | 97.97% | -0.13 pts | -1.38 a +1.11 | 19 |
| deportes_previo | optimista | 45 | 41 | 98.09c | 97.78% | -0.31 pts | -4.67 a +4.05 | 1 |
| deportes_previo | conservadora | 42 | 40 | 98.03c | 97.62% | -0.41 pts | -5.08 a +4.25 | 1 |
| otros_cierre | todas | 176 | 65 | 98.80c | 100.00% | +1.20 pts | +1.06 a +1.34 | 0 |
| otros_cierre | optimista | 19 | 11 | 98.68c | 100.00% | +1.32 pts | +0.89 a +1.74 | 0 |
| otros_cierre | conservadora | 18 | 10 | 98.68c | 100.00% | +1.32 pts | +0.88 a +1.77 | 0 |
| post_fin_95_97 | todas | 36 | 26 | 96.02c | 100.00% | +3.98 pts | +3.72 a +4.23 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 1835 | 621 | 98.45c | 98.86% | +0.40 pts | -0.25 a +1.06 | 21 |
| TOTAL | optimista | 231 | 128 | 98.35c | 98.70% | +0.35 pts | -1.13 a +1.82 | 3 |
| TOTAL | conservadora | 208 | 124 | 98.26c | 98.56% | +0.29 pts | -1.35 a +1.93 | 3 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.8c -> pago 0.0 | deportes_previo | Spread: Kidderminster Harriers FC (-3.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.7c -> pago 0.0 | deportes_previo | Spread: Sheffield Wednesday FC (-3.5)
- 97.5c -> pago 0.0 | deportes_previo | Spread: Murray State Racers (-34.5)
- 97.5c -> pago 0.0 | deportes_previo | Spread: UC Irvine Anteaters (-33.5)
- 97.4c -> pago 0.0 | deportes_previo | Spread: Thunder (-10.5)

## Veredicto

El periodo sigue abierto (4.6 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: +0.35 pts (IC95 -1.13 a +1.82; n=231, 128 eventos, 3 perdidas)
- Conservadora: +0.29 pts (IC95 -1.35 a +1.93; n=208, 124 eventos, 3 perdidas)
