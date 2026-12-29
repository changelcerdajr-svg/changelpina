# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 18.2 de 28 | corridas: 468
- Dias efectivos (con datos para ver llenados): 13.6 de 18.2
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 85 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 76 corridas
- Capital inicial: $1,000.00 | valor actual: $1,046.31 | P&L: $+46.31 (+4.63%)
- Efectivo libre: $366.86 | en ordenes abiertas: $517.71 (11) | en posiciones: $160.18 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 709 colocadas, 131 llenadas, 318 tocadas sin llenarse (sorteo 30%), 249 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 43 | 98.98c | 97.51% | 87.9-99.6% | -1.47 pts | $-33.30 | 0.21 |
| deportes_previo | 50 | 98.03c | 100.00% | 92.9-100.0% | +1.97 pts | $+50.37 | 0.26 |
| otros_cierre | 28 | 99.07c | 100.00% | 87.9-100.0% | +0.93 pts | $+13.62 | 0.33 |
| post_fin_95_97 | 7 | 96.32c | 100.00% | 64.6-100.0% | +3.68 pts | $+14.07 | 0.65 |
| TOTAL | 128 | 98.48c | 99.16% | 95.7-99.9% | +0.68 pts | $+44.75 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 99.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $51.99 | 96.9c | 99.6c | post_fin_95_97 |  | Will the highest temperature in New York City be between 50°F and 51°F on Decemb |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 6818 | sin dato: 0 | abiertas: 473 | abiertas mas de 7 dias despues de su fecha de fin: 3
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2605 | 155 | 98.77c | 99.58% | +0.81 pts | +0.44 a +1.17 | 11 |
| cripto_cierre | tocadas | 1836 | 123 | 98.64c | 99.40% | +0.76 pts | +0.25 a +1.28 | 11 |
| deportes_previo | todas | 3280 | 286 | 98.10c | 98.46% | +0.36 pts | -0.18 a +0.89 | 52 |
| deportes_previo | tocadas | 2668 | 273 | 97.99c | 98.22% | +0.23 pts | -0.42 a +0.88 | 49 |
| otros_cierre | todas | 859 | 65 | 98.90c | 99.88% | +0.99 pts | +0.73 a +1.25 | 1 |
| otros_cierre | tocadas | 579 | 56 | 98.71c | 99.83% | +1.12 pts | +0.75 a +1.48 | 1 |
| post_fin_95_97 | todas | 74 | 32 | 96.14c | 100.00% | +3.86 pts | +3.70 a +4.03 | 0 |
| post_fin_95_97 | tocadas | 59 | 29 | 96.16c | 100.00% | +3.84 pts | +3.69 a +3.98 | 0 |
| TOTAL | todas | 6818 | 519 | 98.44c | 99.08% | +0.65 pts | +0.35 a +0.94 | 64 |
| TOTAL | tocadas | 5142 | 465 | 98.28c | 98.84% | +0.56 pts | +0.17 a +0.95 | 61 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | Spread: TOP Oss (-3.5)
- 98.8c -> pago 0.0 | cripto_cierre | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | deportes_previo | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.6c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $49,000 on December 22?
- 98.5c -> pago 0.0 | cripto_cierre | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.4c -> pago 0.0 | cripto_cierre | SpaceX (SPCX) Up or Down - December 21, 12:15PM-12:30PM ET

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: +0.59 pts (IC95 -0.13 a +1.31; n=931, 451 eventos, 10 perdidas)
- Conservadora: +0.55 pts (IC95 -0.22 a +1.32; n=869, 428 eventos, 10 perdidas)
