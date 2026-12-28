# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 17.7 de 28 | corridas: 454
- Dias efectivos (con datos para ver llenados): 13.0 de 17.7
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 66 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 62 corridas
- Capital inicial: $1,000.00 | valor actual: $1,039.85 | P&L: $+39.85 (+3.99%)
- Efectivo libre: $312.16 | en ordenes abiertas: $411.27 (8) | en posiciones: $316.41 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 689 colocadas, 128 llenadas, 311 tocadas sin llenarse (sorteo 30%), 242 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 40 | 98.95c | 97.38% | 87.1-99.6% | -1.56 pts | $-33.77 | 0.20 |
| deportes_previo | 45 | 98.05c | 100.00% | 92.1-100.0% | +1.95 pts | $+45.92 | 0.26 |
| otros_cierre | 28 | 99.07c | 100.00% | 87.9-100.0% | +0.93 pts | $+13.62 | 0.33 |
| post_fin_95_97 | 7 | 96.32c | 100.00% | 64.6-100.0% | +3.68 pts | $+14.07 | 0.65 |
| TOTAL | 120 | 98.49c | 99.12% | 95.4-99.9% | +0.63 pts | $+39.84 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 99.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $51.99 | 96.9c | 96.9c | post_fin_95_97 |  | Will the highest temperature in New York City be between 50°F and 51°F on Decemb |
| $44.14 | 97.5c | 97.5c | deportes_previo |  | Spread: Tamworth FC (-3.5) |
| $51.90 | 99.8c | 99.6c | cripto_cierre |  | Will the price of Bitcoin be between $40,000 and $42,000 on December 28? |
| $7.88 | 99.4c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $42,000 and $44,000 on December 28? |
| $44.21 | 99.3c | 99.3c | cripto_cierre |  | Will the price of Bitcoin be between $44,000 and $46,000 on December 28? |
| $8.10 | 97.9c | 97.6c | deportes_previo |  | FC Porto vs. CD Nacional: Neither team to score first? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 6497 | sin dato: 0 | abiertas: 513 | abiertas mas de 7 dias despues de su fecha de fin: 3
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2479 | 151 | 98.77c | 99.56% | +0.79 pts | +0.40 a +1.17 | 11 |
| cripto_cierre | tocadas | 1758 | 121 | 98.64c | 99.37% | +0.73 pts | +0.19 a +1.27 | 11 |
| deportes_previo | todas | 3155 | 276 | 98.11c | 98.49% | +0.39 pts | -0.15 a +0.93 | 49 |
| deportes_previo | tocadas | 2581 | 262 | 97.99c | 98.28% | +0.28 pts | -0.36 a +0.93 | 46 |
| otros_cierre | todas | 790 | 61 | 98.89c | 99.87% | +0.98 pts | +0.70 a +1.27 | 1 |
| otros_cierre | tocadas | 535 | 53 | 98.72c | 99.81% | +1.09 pts | +0.70 a +1.48 | 1 |
| post_fin_95_97 | todas | 73 | 31 | 96.15c | 100.00% | +3.85 pts | +3.69 a +4.01 | 0 |
| post_fin_95_97 | tocadas | 58 | 28 | 96.18c | 100.00% | +3.82 pts | +3.67 a +3.96 | 0 |
| TOTAL | todas | 6497 | 501 | 98.43c | 99.08% | +0.65 pts | +0.35 a +0.95 | 61 |
| TOTAL | tocadas | 4932 | 449 | 98.28c | 98.85% | +0.57 pts | +0.18 a +0.97 | 58 |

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
