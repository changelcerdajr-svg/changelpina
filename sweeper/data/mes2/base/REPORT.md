# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 17.2 de 28 | corridas: 441
- Dias efectivos (con datos para ver llenados): 12.5 de 17.2
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 61 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 49 corridas
- Capital inicial: $1,000.00 | valor actual: $1,037.22 | P&L: $+37.22 (+3.72%)
- Efectivo libre: $364.71 | en ordenes abiertas: $348.12 (8) | en posiciones: $323.03 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 662 colocadas, 121 llenadas, 294 tocadas sin llenarse (sorteo 30%), 239 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 38 | 98.93c | 97.24% | 86.5-99.5% | -1.69 pts | $-34.53 | 0.19 |
| deportes_previo | 43 | 98.05c | 100.00% | 91.8-100.0% | +1.95 pts | $+44.67 | 0.26 |
| otros_cierre | 28 | 99.07c | 100.00% | 87.9-100.0% | +0.93 pts | $+13.62 | 0.33 |
| post_fin_95_97 | 6 | 96.29c | 100.00% | 61.0-100.0% | +3.71 pts | $+12.10 | 0.64 |
| TOTAL | 115 | 98.50c | 99.09% | 95.2-99.8% | +0.59 pts | $+35.86 | 0.27 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 99.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $54.29 | 96.5c | 98.1c | post_fin_95_97 |  | Will the highest temperature in Los Angeles be between 68°F and 69°F on December |
| $54.34 | 99.0c | 99.4c | cripto_cierre |  | Will Bitcoin reach $54,000 December 21-27? |
| $54.34 | 99.6c | 99.6c | cripto_cierre |  | Will Bitcoin reach $56,000 December 21-27? |
| $51.85 | 97.8c | 98.0c | deportes_previo |  | Spread: Arema FC (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 6358 | sin dato: 0 | abiertas: 382 | abiertas mas de 7 dias despues de su fecha de fin: 3
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2377 | 145 | 98.76c | 99.62% | +0.86 pts | +0.50 a +1.22 | 9 |
| cripto_cierre | tocadas | 1676 | 117 | 98.63c | 99.46% | +0.83 pts | +0.32 a +1.35 | 9 |
| deportes_previo | todas | 3140 | 273 | 98.11c | 98.49% | +0.38 pts | -0.16 a +0.93 | 49 |
| deportes_previo | tocadas | 2572 | 261 | 97.99c | 98.27% | +0.28 pts | -0.37 a +0.93 | 46 |
| otros_cierre | todas | 777 | 61 | 98.89c | 99.87% | +0.98 pts | +0.70 a +1.27 | 1 |
| otros_cierre | tocadas | 526 | 53 | 98.72c | 99.81% | +1.09 pts | +0.69 a +1.49 | 1 |
| post_fin_95_97 | todas | 64 | 29 | 96.16c | 100.00% | +3.84 pts | +3.66 a +4.02 | 0 |
| post_fin_95_97 | tocadas | 51 | 26 | 96.20c | 100.00% | +3.80 pts | +3.64 a +3.97 | 0 |
| TOTAL | todas | 6358 | 491 | 98.43c | 99.10% | +0.67 pts | +0.37 a +0.97 | 59 |
| TOTAL | tocadas | 4825 | 443 | 98.27c | 98.87% | +0.60 pts | +0.20 a +0.99 | 56 |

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
