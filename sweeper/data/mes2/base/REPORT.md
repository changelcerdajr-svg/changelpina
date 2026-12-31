# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 20.9 de 28 | corridas: 541
- Dias efectivos (con datos para ver llenados): 16.3 de 20.9
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 215 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 149 corridas
- Capital inicial: $1,000.00 | valor actual: $1,057.06 | P&L: $+57.06 (+5.71%)
- Efectivo libre: $424.37 | en ordenes abiertas: $314.20 (6) | en posiciones: $318.78 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 792 colocadas, 148 llenadas, 363 tocadas sin llenarse (sorteo 30%), 275 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 44 | 98.99c | 97.57% | 88.2-99.6% | -1.42 pts | $-33.09 | 0.21 |
| deportes_previo | 59 | 98.14c | 100.00% | 93.9-100.0% | +1.86 pts | $+56.72 | 0.25 |
| otros_cierre | 30 | 99.03c | 100.00% | 88.6-100.0% | +0.97 pts | $+15.22 | 0.33 |
| post_fin_95_97 | 9 | 96.23c | 100.00% | 70.1-100.0% | +3.77 pts | $+18.50 | 0.59 |
| TOTAL | 142 | 98.47c | 99.25% | 96.1-99.9% | +0.78 pts | $+57.35 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 97.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $52.70 | 98.5c | 98.8c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $52.70 | 98.5c | 99.4c | deportes_previo |  | Bowie St. Bulldogs vs. Howard Bison |
| $52.38 | 97.4c | 97.4c | deportes_previo |  | Spread: Eastern Illinois Panthers (-17.5) |
| $52.81 | 99.3c | 99.5c | deportes_previo |  | Cornell Big Red vs. Gonzaga Bulldogs |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 8087 | sin dato: 0 | abiertas: 2784 | abiertas mas de 7 dias despues de su fecha de fin: 3
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2987 | 179 | 98.78c | 99.46% | +0.68 pts | +0.30 a +1.07 | 16 |
| cripto_cierre | tocadas | 2052 | 141 | 98.65c | 99.22% | +0.57 pts | +0.01 a +1.14 | 16 |
| deportes_previo | todas | 3924 | 325 | 98.10c | 98.41% | +0.31 pts | -0.17 a +0.79 | 64 |
| deportes_previo | tocadas | 3137 | 312 | 97.98c | 98.23% | +0.25 pts | -0.33 a +0.82 | 57 |
| otros_cierre | todas | 1089 | 78 | 98.88c | 99.91% | +1.03 pts | +0.82 a +1.24 | 1 |
| otros_cierre | tocadas | 728 | 70 | 98.69c | 99.86% | +1.17 pts | +0.88 a +1.46 | 1 |
| post_fin_95_97 | todas | 87 | 40 | 96.10c | 100.00% | +3.90 pts | +3.74 a +4.05 | 0 |
| post_fin_95_97 | tocadas | 70 | 36 | 96.14c | 100.00% | +3.86 pts | +3.72 a +4.00 | 0 |
| TOTAL | todas | 8087 | 598 | 98.43c | 99.02% | +0.58 pts | +0.31 a +0.86 | 81 |
| TOTAL | tocadas | 5987 | 539 | 98.27c | 98.79% | +0.51 pts | +0.15 a +0.88 | 74 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 99.0c -> pago 0.0 | deportes_previo | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | Spread: TOP Oss (-3.5)
- 98.8c -> pago 0.0 | cripto_cierre | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | deportes_previo | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.7c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $50,000 on December 30?
- 98.6c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $49,000 on December 22?

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: +0.59 pts (IC95 -0.13 a +1.31; n=931, 451 eventos, 10 perdidas)
- Conservadora: +0.55 pts (IC95 -0.22 a +1.32; n=869, 428 eventos, 10 perdidas)
