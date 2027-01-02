# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 22.5 de 28 | corridas: 584
- Dias efectivos (con datos para ver llenados): 17.8 de 22.5
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 345 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 192 corridas
- Capital inicial: $1,000.00 | valor actual: $1,064.51 | P&L: $+64.51 (+6.45%)
- Efectivo libre: $427.37 | en ordenes abiertas: $371.85 (7) | en posiciones: $266.12 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 834 colocadas, 156 llenadas, 382 tocadas sin llenarse (sorteo 30%), 289 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 45 | 98.96c | 97.62% | 88.4-99.6% | -1.34 pts | $-31.84 | 0.21 |
| deportes_previo | 65 | 98.13c | 100.00% | 94.4-100.0% | +1.87 pts | $+62.88 | 0.26 |
| otros_cierre | 32 | 99.06c | 100.00% | 89.3-100.0% | +0.94 pts | $+15.80 | 0.53 |
| post_fin_95_97 | 9 | 96.23c | 100.00% | 70.1-100.0% | +3.77 pts | $+18.50 | 0.59 |
| TOTAL | 151 | 98.46c | 99.29% | 96.3-99.9% | +0.83 pts | $+65.34 | 0.32 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.18 | 99.7c | 98.0c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $52.70 | 98.5c | 98.8c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $53.06 | 99.2c | 98.5c | deportes_previo |  | Spread: Genoa CFC (-3.5) |
| $53.05 | 99.2c | 99.2c | deportes_previo |  | Spread: Cagliari Calcio (-3.5) |
| $53.13 | 97.1c | 97.7c | deportes_previo |  | Spread: Cultural Leonesa (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 11014 | sin dato: 0 | abiertas: 921 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3735 | 198 | 98.88c | 99.44% | +0.56 pts | +0.21 a +0.91 | 21 |
| cripto_cierre | tocadas | 2289 | 154 | 98.67c | 99.08% | +0.42 pts | -0.16 a +0.99 | 21 |
| deportes_previo | todas | 4418 | 349 | 98.14c | 98.47% | +0.33 pts | -0.10 a +0.77 | 70 |
| deportes_previo | tocadas | 3462 | 335 | 98.00c | 98.25% | +0.26 pts | -0.27 a +0.78 | 63 |
| otros_cierre | todas | 2765 | 88 | 99.03c | 99.71% | +0.68 pts | +0.21 a +1.15 | 8 |
| otros_cierre | tocadas | 1493 | 80 | 98.75c | 99.53% | +0.78 pts | +0.11 a +1.45 | 7 |
| post_fin_95_97 | todas | 96 | 47 | 96.09c | 100.00% | +3.91 pts | +3.77 a +4.05 | 0 |
| post_fin_95_97 | tocadas | 78 | 43 | 96.13c | 100.00% | +3.87 pts | +3.74 a +4.00 | 0 |
| TOTAL | todas | 11014 | 652 | 98.59c | 99.12% | +0.53 pts | +0.30 a +0.76 | 99 |
| TOTAL | tocadas | 7322 | 586 | 98.34c | 98.79% | +0.45 pts | +0.11 a +0.79 | 91 |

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
