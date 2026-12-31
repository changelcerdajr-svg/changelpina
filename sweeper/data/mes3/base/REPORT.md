# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-26T13:11:35Z | dias corridos: 4.7 de 28 | corridas: 128
- Dias efectivos (con datos para ver llenados): 4.7 de 4.7
- Categorias corregidas y escaner completo desde: 2026-12-26T13:12:49Z
- Escaner: 174 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 128 corridas
- Capital inicial: $1,000.00 | valor actual: $1,023.64 | P&L: $+23.64 (+2.36%)
- Efectivo libre: $310.45 | en ordenes abiertas: $509.75 (10) | en posiciones: $203.89 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 142 colocadas, 24 llenadas, 2 que solo se habrian llenado en la lectura optimista, 108 expiradas, 0 sin dato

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
| $50.89 | 99.7c | 99.8c | cripto_cierre |  | Will Bitcoin reach $54,000 on December 30? |
| $50.89 | 99.8c | 99.8c | cripto_cierre |  | Will Bitcoin reach $55,000 on December 30? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 1892 | sin dato: 0 | abiertas: 1738 | abiertas mas de 7 dias despues de su fecha de fin: 0
- Orden de $50 por mercado, medida con ventas reales. "Optimista": se vendieron todas sus acciones al limite o mejor. "Conservadora": se vendieron al menos 1 tick por debajo del limite.
- El IC95 agrupa los mercados del mismo evento.

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 695 | 215 | 98.97c | 99.57% | +0.60 pts | +0.11 a +1.09 | 3 |
| cripto_cierre | optimista | 160 | 70 | 98.53c | 98.12% | -0.41 pts | -2.57 a +1.76 | 3 |
| cripto_cierre | conservadora | 141 | 69 | 98.41c | 97.87% | -0.54 pts | -3.00 a +1.92 | 3 |
| deportes_previo | todas | 976 | 343 | 98.08c | 97.95% | -0.13 pts | -1.33 a +1.08 | 20 |
| deportes_previo | optimista | 49 | 43 | 98.07c | 97.96% | -0.11 pts | -4.12 a +3.90 | 1 |
| deportes_previo | conservadora | 46 | 42 | 98.02c | 97.83% | -0.20 pts | -4.46 a +4.07 | 1 |
| otros_cierre | todas | 185 | 72 | 98.76c | 100.00% | +1.24 pts | +1.10 a +1.37 | 0 |
| otros_cierre | optimista | 19 | 11 | 98.68c | 100.00% | +1.32 pts | +0.89 a +1.74 | 0 |
| otros_cierre | conservadora | 18 | 10 | 98.68c | 100.00% | +1.32 pts | +0.88 a +1.77 | 0 |
| post_fin_95_97 | todas | 36 | 26 | 96.02c | 100.00% | +3.98 pts | +3.72 a +4.23 | 0 |
| post_fin_95_97 | optimista | 10 | 9 | 96.01c | 100.00% | +3.99 pts | +3.50 a +4.48 | 0 |
| post_fin_95_97 | conservadora | 9 | 8 | 96.07c | 100.00% | +3.93 pts | +3.40 a +4.46 | 0 |
| TOTAL | todas | 1892 | 653 | 98.43c | 98.78% | +0.35 pts | -0.30 a +1.00 | 23 |
| TOTAL | optimista | 238 | 132 | 98.34c | 98.32% | -0.02 pts | -1.68 a +1.64 | 4 |
| TOTAL | conservadora | 214 | 128 | 98.25c | 98.13% | -0.12 pts | -1.97 a +1.72 | 4 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 98.2c -> pago 0.0 | deportes_previo | Hull City AFC vs. Leeds United FC: Leeds United FC O/U 4.5
- 98.1c -> pago 0.0 | deportes_previo | Spread: Thunder (-14.5)
- 98.0c -> pago 0.0 | deportes_previo | Spread: Thunder (-12.5)
- 97.8c -> pago 0.0 | deportes_previo | Spread: Kidderminster Harriers FC (-3.5)
- 97.7c -> pago 0.0 | cripto_cierre | Ethereum Up or Down - December 27, 12:00PM-4:00PM ET
- 97.7c -> pago 0.0 | deportes_previo | Spread: Sheffield Wednesday FC (-3.5)
- 97.6c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $51,000 on December 30?
- 97.5c -> pago 0.0 | deportes_previo | Spread: Murray State Racers (-34.5)
- 97.5c -> pago 0.0 | deportes_previo | Spread: UC Irvine Anteaters (-33.5)

## Veredicto

El periodo sigue abierto (4.7 de 28 dias). Hasta ahora: **No concluyente**. "Positivo" exige que el limite inferior del IC95 pase de 0 en las dos lecturas, con al menos 100 casos.

- Optimista: -0.02 pts (IC95 -1.68 a +1.64; n=238, 132 eventos, 4 perdidas)
- Conservadora: -0.12 pts (IC95 -1.97 a +1.72; n=214, 128 eventos, 4 perdidas)
