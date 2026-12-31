# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 20.0 de 28 | corridas: 516
- Dias efectivos (con datos para ver llenados): 15.3 de 20.0
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 169 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 124 corridas
- Capital inicial: $1,000.00 | valor actual: $1,053.99 | P&L: $+53.99 (+5.40%)
- Efectivo libre: $422.08 | en ordenes abiertas: $365.57 (7) | en posiciones: $266.17 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 770 colocadas, 144 llenadas, 352 tocadas sin llenarse (sorteo 30%), 267 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 43 | 98.98c | 97.51% | 87.9-99.6% | -1.47 pts | $-33.30 | 0.21 |
| deportes_previo | 58 | 98.12c | 100.00% | 93.8-100.0% | +1.88 pts | $+56.18 | 0.25 |
| otros_cierre | 30 | 99.03c | 100.00% | 88.6-100.0% | +0.97 pts | $+15.22 | 0.33 |
| post_fin_95_97 | 8 | 96.39c | 100.00% | 67.6-100.0% | +3.61 pts | $+15.73 | 0.65 |
| TOTAL | 139 | 98.48c | 99.23% | 96.0-99.9% | +0.75 pts | $+53.83 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 99.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $52.70 | 95.0c | 95.0c | post_fin_95_97 |  | Spread: Kentucky (-11.5) |
| $52.70 | 98.5c | 98.9c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $52.59 | 99.6c | 99.2c | cripto_cierre |  | Will Bitcoin reach $53,000 on December 30? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 7685 | sin dato: 0 | abiertas: 567 | abiertas mas de 7 dias despues de su fecha de fin: 3
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2841 | 171 | 98.77c | 99.54% | +0.77 pts | +0.42 a +1.12 | 13 |
| cripto_cierre | tocadas | 1969 | 135 | 98.64c | 99.34% | +0.70 pts | +0.19 a +1.21 | 13 |
| deportes_previo | todas | 3817 | 311 | 98.11c | 98.41% | +0.31 pts | -0.18 a +0.80 | 62 |
| deportes_previo | tocadas | 3038 | 298 | 97.99c | 98.24% | +0.25 pts | -0.34 a +0.84 | 55 |
| otros_cierre | todas | 944 | 72 | 98.88c | 99.89% | +1.02 pts | +0.78 a +1.26 | 1 |
| otros_cierre | tocadas | 648 | 63 | 98.70c | 99.85% | +1.15 pts | +0.82 a +1.47 | 1 |
| post_fin_95_97 | todas | 83 | 36 | 96.13c | 100.00% | +3.87 pts | +3.72 a +4.02 | 0 |
| post_fin_95_97 | tocadas | 67 | 33 | 96.16c | 100.00% | +3.84 pts | +3.70 a +3.98 | 0 |
| TOTAL | todas | 7685 | 569 | 98.43c | 99.03% | +0.60 pts | +0.32 a +0.89 | 76 |
| TOTAL | tocadas | 5722 | 511 | 98.27c | 98.82% | +0.55 pts | +0.18 a +0.91 | 69 |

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
