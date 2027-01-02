# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 22.2 de 28 | corridas: 577
- Dias efectivos (con datos para ver llenados): 17.6 de 22.2
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 309 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 185 corridas
- Capital inicial: $1,000.00 | valor actual: $1,062.64 | P&L: $+62.64 (+6.26%)
- Efectivo libre: $428.06 | en ordenes abiertas: $477.60 (9) | en posiciones: $158.12 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 828 colocadas, 152 llenadas, 380 tocadas sin llenarse (sorteo 30%), 287 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 44 | 98.99c | 97.57% | 88.2-99.6% | -1.42 pts | $-33.09 | 0.21 |
| deportes_previo | 65 | 98.13c | 100.00% | 94.4-100.0% | +1.87 pts | $+62.88 | 0.26 |
| otros_cierre | 31 | 99.05c | 100.00% | 89.0-100.0% | +0.95 pts | $+15.49 | 0.54 |
| post_fin_95_97 | 9 | 96.23c | 100.00% | 70.1-100.0% | +3.77 pts | $+18.50 | 0.59 |
| TOTAL | 149 | 98.46c | 99.28% | 96.3-99.9% | +0.82 pts | $+63.78 | 0.32 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.18 | 99.7c | 97.6c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $52.70 | 98.5c | 98.5c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $51.24 | 99.4c | 99.5c | otros_cierre |  | Will Glean's valuation hit (LOW) $5.5B by December 31? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 10874 | sin dato: 0 | abiertas: 907 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3722 | 195 | 98.88c | 99.46% | +0.59 pts | +0.24 a +0.93 | 20 |
| cripto_cierre | tocadas | 2280 | 151 | 98.67c | 99.12% | +0.45 pts | -0.12 a +1.02 | 20 |
| deportes_previo | todas | 4408 | 348 | 98.14c | 98.47% | +0.33 pts | -0.10 a +0.76 | 70 |
| deportes_previo | tocadas | 3452 | 333 | 97.99c | 98.25% | +0.25 pts | -0.28 a +0.78 | 63 |
| otros_cierre | todas | 2648 | 87 | 99.02c | 99.70% | +0.68 pts | +0.19 a +1.16 | 8 |
| otros_cierre | tocadas | 1448 | 79 | 98.74c | 99.52% | +0.78 pts | +0.09 a +1.47 | 7 |
| post_fin_95_97 | todas | 96 | 47 | 96.09c | 100.00% | +3.91 pts | +3.77 a +4.05 | 0 |
| post_fin_95_97 | tocadas | 78 | 43 | 96.13c | 100.00% | +3.87 pts | +3.74 a +4.00 | 0 |
| TOTAL | todas | 10874 | 647 | 98.59c | 99.12% | +0.53 pts | +0.30 a +0.77 | 98 |
| TOTAL | tocadas | 7258 | 580 | 98.33c | 98.79% | +0.46 pts | +0.12 a +0.80 | 90 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.2c -> pago 0.0 | deportes_previo | Spread: Preston North End FC (-2.5)
- 99.2c -> pago 0.0 | otros_cierre | Will Netflix Game Controller be #1 Free App in the US Apple App Store on January 1?
- 99.0c -> pago 0.0 | deportes_previo | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | Spread: TOP Oss (-3.5)
- 98.8c -> pago 0.0 | cripto_cierre | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | deportes_previo | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.7c -> pago 0.0 | cripto_cierre | Will Bitcoin reach $50,000 on December 30?

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: +0.59 pts (IC95 -0.13 a +1.31; n=931, 451 eventos, 10 perdidas)
- Conservadora: +0.55 pts (IC95 -0.22 a +1.32; n=869, 428 eventos, 10 perdidas)
