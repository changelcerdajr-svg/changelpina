# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 21.3 de 28 | corridas: 551
- Dias efectivos (con datos para ver llenados): 16.6 de 21.3
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 238 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 159 corridas
- Capital inicial: $1,000.00 | valor actual: $1,059.32 | P&L: $+59.32 (+5.93%)
- Efectivo libre: $425.03 | en ordenes abiertas: $474.00 (9) | en posiciones: $160.89 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 800 colocadas, 148 llenadas, 365 tocadas sin llenarse (sorteo 30%), 278 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 44 | 98.99c | 97.57% | 88.2-99.6% | -1.42 pts | $-33.09 | 0.21 |
| deportes_previo | 62 | 98.15c | 100.00% | 94.2-100.0% | +1.85 pts | $+59.29 | 0.26 |
| otros_cierre | 30 | 99.03c | 100.00% | 88.6-100.0% | +0.97 pts | $+15.22 | 0.33 |
| post_fin_95_97 | 9 | 96.23c | 100.00% | 70.1-100.0% | +3.77 pts | $+18.50 | 0.59 |
| TOTAL | 145 | 98.47c | 99.26% | 96.2-99.9% | +0.80 pts | $+59.92 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 97.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $52.70 | 98.5c | 99.2c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 8968 | sin dato: 0 | abiertas: 2099 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3127 | 185 | 98.79c | 99.39% | +0.60 pts | +0.19 a +1.01 | 19 |
| cripto_cierre | tocadas | 2121 | 144 | 98.65c | 99.10% | +0.46 pts | -0.15 a +1.06 | 19 |
| deportes_previo | todas | 4041 | 333 | 98.10c | 98.45% | +0.35 pts | -0.12 a +0.82 | 64 |
| deportes_previo | tocadas | 3220 | 320 | 97.98c | 98.28% | +0.30 pts | -0.26 a +0.86 | 57 |
| otros_cierre | todas | 1713 | 82 | 98.89c | 99.65% | +0.76 pts | +0.12 a +1.40 | 6 |
| otros_cierre | tocadas | 1143 | 74 | 98.68c | 99.48% | +0.79 pts | -0.13 a +1.71 | 6 |
| post_fin_95_97 | todas | 87 | 40 | 96.10c | 100.00% | +3.90 pts | +3.74 a +4.05 | 0 |
| post_fin_95_97 | tocadas | 70 | 36 | 96.14c | 100.00% | +3.86 pts | +3.72 a +4.00 | 0 |
| TOTAL | todas | 8968 | 616 | 98.47c | 99.02% | +0.55 pts | +0.27 a +0.83 | 89 |
| TOTAL | tocadas | 6554 | 554 | 98.30c | 98.77% | +0.47 pts | +0.10 a +0.85 | 82 |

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
