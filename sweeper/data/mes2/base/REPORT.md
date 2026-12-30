# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 19.1 de 28 | corridas: 492
- Dias efectivos (con datos para ver llenados): 14.5 de 19.1
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 135 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 100 corridas
- Capital inicial: $1,000.00 | valor actual: $1,046.79 | P&L: $+46.79 (+4.68%)
- Efectivo libre: $418.42 | en ordenes abiertas: $362.82 (7) | en posiciones: $265.17 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 738 colocadas, 134 llenadas, 339 tocadas sin llenarse (sorteo 30%), 258 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 43 | 98.98c | 97.51% | 87.9-99.6% | -1.47 pts | $-33.30 | 0.21 |
| deportes_previo | 50 | 98.03c | 100.00% | 92.9-100.0% | +1.97 pts | $+50.37 | 0.26 |
| otros_cierre | 28 | 99.07c | 100.00% | 87.9-100.0% | +0.93 pts | $+13.62 | 0.33 |
| post_fin_95_97 | 8 | 96.39c | 100.00% | 67.6-100.0% | +3.61 pts | $+15.73 | 0.65 |
| TOTAL | 129 | 98.47c | 99.17% | 95.7-99.9% | +0.70 pts | $+46.42 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 99.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $52.33 | 99.1c | 99.6c | deportes_previo |  | East Texas A&M Lions vs. Texas Longhorns |
| $52.33 | 97.5c | 97.5c | deportes_previo |  | Oral Roberts Golden Eagles vs. TCU Horned Frogs |
| $52.33 | 99.3c | 99.3c | deportes_previo |  | New Hampshire Wildcats vs. Iowa State Cyclones |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 7223 | sin dato: 0 | abiertas: 523 | abiertas mas de 7 dias despues de su fecha de fin: 3
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2704 | 163 | 98.77c | 99.52% | +0.75 pts | +0.38 a +1.12 | 13 |
| cripto_cierre | tocadas | 1897 | 130 | 98.64c | 99.31% | +0.67 pts | +0.15 a +1.20 | 13 |
| deportes_previo | todas | 3561 | 299 | 98.11c | 98.41% | +0.30 pts | -0.21 a +0.82 | 58 |
| deportes_previo | tocadas | 2842 | 286 | 98.00c | 98.19% | +0.19 pts | -0.43 a +0.81 | 53 |
| otros_cierre | todas | 878 | 67 | 98.89c | 99.89% | +1.00 pts | +0.74 a +1.25 | 1 |
| otros_cierre | tocadas | 592 | 59 | 98.71c | 99.83% | +1.13 pts | +0.77 a +1.48 | 1 |
| post_fin_95_97 | todas | 80 | 35 | 96.15c | 100.00% | +3.85 pts | +3.70 a +4.00 | 0 |
| post_fin_95_97 | tocadas | 65 | 32 | 96.18c | 100.00% | +3.82 pts | +3.69 a +3.96 | 0 |
| TOTAL | todas | 7223 | 543 | 98.43c | 99.02% | +0.59 pts | +0.30 a +0.89 | 72 |
| TOTAL | tocadas | 5396 | 489 | 98.28c | 98.79% | +0.51 pts | +0.13 a +0.89 | 67 |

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
