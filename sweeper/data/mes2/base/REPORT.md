# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 21.1 de 28 | corridas: 546
- Dias efectivos (con datos para ver llenados): 16.4 de 21.1
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 228 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 154 corridas
- Capital inicial: $1,000.00 | valor actual: $1,058.81 | P&L: $+58.81 (+5.88%)
- Efectivo libre: $425.75 | en ordenes abiertas: $420.11 (8) | en posiciones: $213.70 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 795 colocadas, 148 llenadas, 364 tocadas sin llenarse (sorteo 30%), 275 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 44 | 98.99c | 97.57% | 88.2-99.6% | -1.42 pts | $-33.09 | 0.21 |
| deportes_previo | 61 | 98.13c | 100.00% | 94.1-100.0% | +1.87 pts | $+58.92 | 0.26 |
| otros_cierre | 30 | 99.03c | 100.00% | 88.6-100.0% | +0.97 pts | $+15.22 | 0.33 |
| post_fin_95_97 | 9 | 96.23c | 100.00% | 70.1-100.0% | +3.77 pts | $+18.50 | 0.59 |
| TOTAL | 144 | 98.46c | 99.26% | 96.2-99.9% | +0.80 pts | $+59.55 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 97.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $52.70 | 98.5c | 98.7c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $52.81 | 99.3c | 99.6c | deportes_previo |  | Cornell Big Red vs. Gonzaga Bulldogs |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 8233 | sin dato: 0 | abiertas: 2697 | abiertas mas de 7 dias despues de su fecha de fin: 3
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2994 | 182 | 98.78c | 99.43% | +0.65 pts | +0.26 a +1.04 | 17 |
| cripto_cierre | tocadas | 2054 | 142 | 98.65c | 99.17% | +0.53 pts | -0.04 a +1.10 | 17 |
| deportes_previo | todas | 3964 | 329 | 98.09c | 98.42% | +0.33 pts | -0.15 a +0.81 | 64 |
| deportes_previo | tocadas | 3176 | 316 | 97.98c | 98.25% | +0.27 pts | -0.29 a +0.84 | 57 |
| otros_cierre | todas | 1188 | 80 | 98.88c | 99.92% | +1.04 pts | +0.84 a +1.23 | 1 |
| otros_cierre | tocadas | 795 | 72 | 98.69c | 99.87% | +1.18 pts | +0.91 a +1.45 | 1 |
| post_fin_95_97 | todas | 87 | 40 | 96.10c | 100.00% | +3.90 pts | +3.74 a +4.05 | 0 |
| post_fin_95_97 | tocadas | 70 | 36 | 96.14c | 100.00% | +3.86 pts | +3.72 a +4.00 | 0 |
| TOTAL | todas | 8233 | 607 | 98.43c | 99.02% | +0.59 pts | +0.31 a +0.86 | 82 |
| TOTAL | tocadas | 6095 | 546 | 98.28c | 98.79% | +0.52 pts | +0.16 a +0.88 | 75 |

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
