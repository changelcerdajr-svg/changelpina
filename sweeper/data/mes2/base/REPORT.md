# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 16.0 de 28 | corridas: 410
- Dias efectivos (con datos para ver llenados): 11.4 de 16.0
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 29 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 18 corridas
- Capital inicial: $1,000.00 | valor actual: $1,083.15 | P&L: $+83.15 (+8.31%)
- Efectivo libre: $432.84 | en ordenes abiertas: $378.71 (7) | en posiciones: $270.41 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 614 colocadas, 109 llenadas, 270 tocadas sin llenarse (sorteo 30%), 228 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 35 | 98.94c | 100.00% | 90.1-100.0% | +1.06 pts | $+19.55 | 0.19 |
| deportes_previo | 37 | 98.10c | 100.00% | 90.6-100.0% | +1.90 pts | $+37.18 | 0.29 |
| otros_cierre | 26 | 99.03c | 100.00% | 87.1-100.0% | +0.97 pts | $+13.13 | 0.30 |
| post_fin_95_97 | 6 | 96.29c | 100.00% | 61.0-100.0% | +3.71 pts | $+12.10 | 0.64 |
| TOTAL | 104 | 98.51c | 100.00% | 96.4-100.0% | +1.49 pts | $+81.96 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.10 | 97.2c | 98.9c | deportes_previo |  | New Jersey Devils vs. Buffalo Sabres: O/U 2.5 |
| $54.10 | 99.6c | 99.5c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 26, 2026? |
| $54.01 | 99.5c | 99.7c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.10 | 99.5c | 99.7c | otros_cierre |  | Will the next GPT Sol model (6.3+) be released on December 26, 2026? |
| $54.10 | 99.6c | 99.8c | cripto_cierre |  | Will Bitcoin reach $53,000 on December 26? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 5981 | sin dato: 0 | abiertas: 334 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2229 | 135 | 98.75c | 99.60% | +0.84 pts | +0.46 a +1.23 | 9 |
| cripto_cierre | tocadas | 1587 | 110 | 98.62c | 99.43% | +0.81 pts | +0.27 a +1.35 | 9 |
| deportes_previo | todas | 2928 | 252 | 98.11c | 98.58% | +0.48 pts | -0.04 a +0.99 | 43 |
| deportes_previo | tocadas | 2418 | 241 | 97.99c | 98.41% | +0.41 pts | -0.20 a +1.02 | 40 |
| otros_cierre | todas | 769 | 57 | 98.89c | 99.87% | +0.98 pts | +0.69 a +1.27 | 1 |
| otros_cierre | tocadas | 523 | 50 | 98.72c | 99.81% | +1.09 pts | +0.69 a +1.49 | 1 |
| post_fin_95_97 | todas | 55 | 27 | 96.20c | 100.00% | +3.80 pts | +3.62 a +3.99 | 0 |
| post_fin_95_97 | tocadas | 44 | 25 | 96.20c | 100.00% | +3.80 pts | +3.61 a +3.99 | 0 |
| TOTAL | todas | 5981 | 455 | 98.43c | 99.14% | +0.71 pts | +0.42 a +1.00 | 53 |
| TOTAL | tocadas | 4572 | 412 | 98.28c | 98.94% | +0.66 pts | +0.28 a +1.04 | 50 |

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
