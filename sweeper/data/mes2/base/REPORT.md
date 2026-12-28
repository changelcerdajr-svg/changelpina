# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 17.4 de 28 | corridas: 446
- Dias efectivos (con datos para ver llenados): 12.7 de 17.4
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 61 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 54 corridas
- Capital inicial: $1,000.00 | valor actual: $1,037.92 | P&L: $+37.92 (+3.79%)
- Efectivo libre: $362.37 | en ordenes abiertas: $392.29 (8) | en posiciones: $281.96 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 670 colocadas, 124 llenadas, 299 tocadas sin llenarse (sorteo 30%), 239 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 40 | 98.95c | 97.38% | 87.1-99.6% | -1.56 pts | $-33.77 | 0.20 |
| deportes_previo | 43 | 98.05c | 100.00% | 91.8-100.0% | +1.95 pts | $+44.67 | 0.26 |
| otros_cierre | 28 | 99.07c | 100.00% | 87.9-100.0% | +0.93 pts | $+13.62 | 0.33 |
| post_fin_95_97 | 6 | 96.29c | 100.00% | 61.0-100.0% | +3.71 pts | $+12.10 | 0.64 |
| TOTAL | 117 | 98.51c | 99.11% | 95.3-99.8% | +0.60 pts | $+36.63 | 0.28 |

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
| $7.84 | 99.0c | 98.9c | deportes_previo |  | Sydney FC vs. Macarthur FC: O/U 7.5 |
| $51.85 | 97.8c | 98.3c | deportes_previo |  | Spread: Arema FC (-3.5) |
| $51.90 | 99.8c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $40,000 and $42,000 on December 28? |
| $7.88 | 99.4c | 99.5c | cripto_cierre |  | Will the price of Bitcoin be between $42,000 and $44,000 on December 28? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 6472 | sin dato: 0 | abiertas: 338 | abiertas mas de 7 dias despues de su fecha de fin: 3
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2467 | 148 | 98.77c | 99.55% | +0.78 pts | +0.40 a +1.17 | 11 |
| cripto_cierre | tocadas | 1749 | 119 | 98.64c | 99.37% | +0.73 pts | +0.18 a +1.27 | 11 |
| deportes_previo | todas | 3146 | 273 | 98.11c | 98.49% | +0.38 pts | -0.16 a +0.93 | 49 |
| deportes_previo | tocadas | 2578 | 261 | 97.99c | 98.27% | +0.28 pts | -0.37 a +0.93 | 46 |
| otros_cierre | todas | 787 | 61 | 98.89c | 99.87% | +0.98 pts | +0.70 a +1.27 | 1 |
| otros_cierre | tocadas | 534 | 53 | 98.72c | 99.81% | +1.09 pts | +0.70 a +1.49 | 1 |
| post_fin_95_97 | todas | 72 | 31 | 96.14c | 100.00% | +3.86 pts | +3.69 a +4.02 | 0 |
| post_fin_95_97 | tocadas | 57 | 28 | 96.18c | 100.00% | +3.82 pts | +3.67 a +3.97 | 0 |
| TOTAL | todas | 6472 | 495 | 98.43c | 99.08% | +0.65 pts | +0.34 a +0.95 | 61 |
| TOTAL | tocadas | 4918 | 446 | 98.28c | 98.85% | +0.57 pts | +0.17 a +0.96 | 58 |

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
