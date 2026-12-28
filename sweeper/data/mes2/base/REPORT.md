# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 17.8 de 28 | corridas: 458
- Dias efectivos (con datos para ver llenados): 13.2 de 17.8
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 72 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 66 corridas
- Capital inicial: $1,000.00 | valor actual: $1,041.61 | P&L: $+41.61 (+4.16%)
- Efectivo libre: $364.88 | en ordenes abiertas: $404.28 (8) | en posiciones: $272.28 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 695 colocadas, 130 llenadas, 314 tocadas sin llenarse (sorteo 30%), 243 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 43 | 98.98c | 97.51% | 87.9-99.6% | -1.47 pts | $-33.30 | 0.21 |
| deportes_previo | 46 | 98.04c | 100.00% | 92.3-100.0% | +1.96 pts | $+47.05 | 0.26 |
| otros_cierre | 28 | 99.07c | 100.00% | 87.9-100.0% | +0.93 pts | $+13.62 | 0.33 |
| post_fin_95_97 | 7 | 96.32c | 100.00% | 64.6-100.0% | +3.68 pts | $+14.07 | 0.65 |
| TOTAL | 124 | 98.50c | 99.14% | 95.6-99.9% | +0.64 pts | $+41.44 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 99.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $51.99 | 96.9c | 97.0c | post_fin_95_97 |  | Will the highest temperature in New York City be between 50°F and 51°F on Decemb |
| $51.87 | 97.5c | 97.5c | deportes_previo |  | Spread: Gil Vicente FC (-3.5) |
| $8.10 | 97.9c | 97.4c | deportes_previo |  | FC Porto vs. CD Nacional: Neither team to score first? |
| $52.11 | 97.2c | 97.2c | deportes_previo |  | Spread: Warriors (-16.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 6637 | sin dato: 0 | abiertas: 436 | abiertas mas de 7 dias despues de su fecha de fin: 3
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2546 | 154 | 98.78c | 99.57% | +0.79 pts | +0.42 a +1.16 | 11 |
| cripto_cierre | tocadas | 1789 | 122 | 98.64c | 99.39% | +0.74 pts | +0.21 a +1.27 | 11 |
| deportes_previo | todas | 3205 | 277 | 98.10c | 98.42% | +0.32 pts | -0.23 a +0.87 | 52 |
| deportes_previo | tocadas | 2619 | 263 | 97.99c | 98.19% | +0.19 pts | -0.47 a +0.86 | 49 |
| otros_cierre | todas | 813 | 62 | 98.90c | 99.88% | +0.97 pts | +0.70 a +1.25 | 1 |
| otros_cierre | tocadas | 542 | 54 | 98.72c | 99.82% | +1.09 pts | +0.71 a +1.48 | 1 |
| post_fin_95_97 | todas | 73 | 31 | 96.15c | 100.00% | +3.85 pts | +3.69 a +4.01 | 0 |
| post_fin_95_97 | tocadas | 58 | 28 | 96.18c | 100.00% | +3.82 pts | +3.67 a +3.96 | 0 |
| TOTAL | todas | 6637 | 506 | 98.44c | 99.06% | +0.62 pts | +0.32 a +0.93 | 64 |
| TOTAL | tocadas | 5008 | 452 | 98.28c | 98.81% | +0.53 pts | +0.13 a +0.93 | 61 |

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
