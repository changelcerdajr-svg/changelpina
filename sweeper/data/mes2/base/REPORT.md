# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 20.2 de 28 | corridas: 522
- Dias efectivos (con datos para ver llenados): 15.5 de 20.2
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 176 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 130 corridas
- Capital inicial: $1,000.00 | valor actual: $1,057.09 | P&L: $+57.09 (+5.71%)
- Efectivo libre: $424.08 | en ordenes abiertas: $419.05 (8) | en posiciones: $213.47 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 776 colocadas, 144 llenadas, 356 tocadas sin llenarse (sorteo 30%), 268 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 43 | 98.98c | 97.51% | 87.9-99.6% | -1.47 pts | $-33.30 | 0.21 |
| deportes_previo | 58 | 98.12c | 100.00% | 93.8-100.0% | +1.88 pts | $+56.18 | 0.25 |
| otros_cierre | 30 | 99.03c | 100.00% | 88.6-100.0% | +0.97 pts | $+15.22 | 0.33 |
| post_fin_95_97 | 9 | 96.23c | 100.00% | 70.1-100.0% | +3.77 pts | $+18.50 | 0.59 |
| TOTAL | 140 | 98.46c | 99.24% | 96.1-99.9% | +0.78 pts | $+56.60 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 99.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $52.70 | 98.5c | 99.4c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $52.59 | 99.6c | 99.4c | cripto_cierre |  | Will Bitcoin reach $53,000 on December 30? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 7749 | sin dato: 0 | abiertas: 1772 | abiertas mas de 7 dias despues de su fecha de fin: 3
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2848 | 172 | 98.77c | 99.51% | +0.73 pts | +0.38 a +1.09 | 14 |
| cripto_cierre | tocadas | 1971 | 136 | 98.64c | 99.29% | +0.65 pts | +0.13 a +1.17 | 14 |
| deportes_previo | todas | 3867 | 317 | 98.10c | 98.41% | +0.31 pts | -0.17 a +0.80 | 63 |
| deportes_previo | tocadas | 3086 | 304 | 97.99c | 98.23% | +0.25 pts | -0.33 a +0.83 | 56 |
| otros_cierre | todas | 951 | 72 | 98.87c | 99.89% | +1.02 pts | +0.79 a +1.26 | 1 |
| otros_cierre | tocadas | 652 | 63 | 98.70c | 99.85% | +1.15 pts | +0.83 a +1.47 | 1 |
| post_fin_95_97 | todas | 83 | 36 | 96.13c | 100.00% | +3.87 pts | +3.72 a +4.02 | 0 |
| post_fin_95_97 | tocadas | 67 | 33 | 96.16c | 100.00% | +3.84 pts | +3.70 a +3.98 | 0 |
| TOTAL | todas | 7749 | 576 | 98.42c | 99.01% | +0.59 pts | +0.31 a +0.87 | 78 |
| TOTAL | tocadas | 5776 | 518 | 98.27c | 98.80% | +0.53 pts | +0.17 a +0.89 | 71 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 99.0c -> pago 0.0 | deportes_previo | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | Spread: TOP Oss (-3.5)
- 98.8c -> pago 0.0 | cripto_cierre | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | deportes_previo | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.6c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $49,000 on December 22?
- 98.5c -> pago 0.0 | cripto_cierre | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: +0.59 pts (IC95 -0.13 a +1.31; n=931, 451 eventos, 10 perdidas)
- Conservadora: +0.55 pts (IC95 -0.22 a +1.32; n=869, 428 eventos, 10 perdidas)
