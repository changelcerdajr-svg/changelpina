# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 19.6 de 28 | corridas: 505
- Dias efectivos (con datos para ver llenados): 15.0 de 19.6
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:50:34Z
- Escaner: 152 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 113 corridas
- Capital inicial: $1,000.00 | valor actual: $1,048.87 | P&L: $+48.87 (+4.89%)
- Efectivo libre: $368.37 | en ordenes abiertas: $367.03 (7) | en posiciones: $314.65 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 749 colocadas, 139 llenadas, 339 tocadas sin llenarse (sorteo 30%), 264 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 43 | 98.98c | 97.51% | 87.9-99.6% | -1.47 pts | $-33.30 | 0.21 |
| deportes_previo | 54 | 98.05c | 100.00% | 93.4-100.0% | +1.95 pts | $+54.01 | 0.26 |
| otros_cierre | 28 | 99.07c | 100.00% | 87.9-100.0% | +0.93 pts | $+13.62 | 0.33 |
| post_fin_95_97 | 8 | 96.39c | 100.00% | 67.6-100.0% | +3.61 pts | $+15.73 | 0.65 |
| TOTAL | 133 | 98.47c | 99.20% | 95.9-99.9% | +0.73 pts | $+50.06 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-54.41 | 97.1c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $54.01 | 99.5c | 99.8c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 26, 2026? |
| $54.18 | 99.7c | 99.7c | otros_cierre |  | Will "Mr. Irrelevant" Opening Weekend Box Office be between 6m and 8m? |
| $52.44 | 99.1c | 96.5c | deportes_previo |  | Spread: Hatta SC (-2.5) |
| $52.44 | 98.9c | 98.9c | deportes_previo |  | Al Wahda FC (UAE) vs. Hatta SC: O/U 7.5 |
| $50.95 | 98.5c | 98.6c | otros_cierre |  | Will NVIDIA (NVDA) close above $130 on December 30? |
| $50.64 | 98.4c | 98.4c | otros_cierre |  | Will Microsoft (MSFT) close above $480 on December 30? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 7449 | sin dato: 0 | abiertas: 459 | abiertas mas de 7 dias despues de su fecha de fin: 3
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2763 | 168 | 98.77c | 99.53% | +0.76 pts | +0.40 a +1.12 | 13 |
| cripto_cierre | tocadas | 1933 | 133 | 98.64c | 99.33% | +0.68 pts | +0.17 a +1.20 | 13 |
| deportes_previo | todas | 3669 | 303 | 98.10c | 98.38% | +0.28 pts | -0.23 a +0.78 | 61 |
| deportes_previo | tocadas | 2935 | 290 | 97.99c | 98.18% | +0.19 pts | -0.42 a +0.79 | 55 |
| otros_cierre | todas | 934 | 69 | 98.88c | 99.89% | +1.02 pts | +0.77 a +1.26 | 1 |
| otros_cierre | tocadas | 642 | 61 | 98.70c | 99.84% | +1.14 pts | +0.82 a +1.47 | 1 |
| post_fin_95_97 | todas | 83 | 36 | 96.13c | 100.00% | +3.87 pts | +3.72 a +4.02 | 0 |
| post_fin_95_97 | tocadas | 67 | 33 | 96.16c | 100.00% | +3.84 pts | +3.70 a +3.98 | 0 |
| TOTAL | todas | 7449 | 555 | 98.42c | 99.01% | +0.59 pts | +0.30 a +0.88 | 75 |
| TOTAL | tocadas | 5577 | 499 | 98.28c | 98.79% | +0.51 pts | +0.14 a +0.89 | 69 |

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
