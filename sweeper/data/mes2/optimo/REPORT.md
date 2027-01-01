# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 21.2 de 28 | corridas: 549
- Dias efectivos (con datos para ver llenados): 16.5 de 21.2
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 237 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 157 corridas
- Capital inicial: $1,000.00 | valor actual: $972.96 | P&L: $-27.04 (-2.70%)
- Efectivo libre: $242.43 | en ordenes abiertas: $485.54 (11) | en posiciones: $247.31 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 840 colocadas, 144 llenadas, 314 tocadas sin llenarse (sorteo 30%), 371 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 30 | 98.96c | 96.54% | 83.3-99.4% | -2.42 pts | $-36.32 | 0.90 |
| cripto_cierre | 40 | 99.06c | 97.32% | 87.1-99.6% | -1.74 pts | $-33.83 | 0.19 |
| deportes_ganador | 41 | 98.20c | 100.00% | 91.4-100.0% | +1.80 pts | $+34.69 | 0.56 |
| otros_cierre | 27 | 99.18c | 100.00% | 87.5-100.0% | +0.82 pts | $+10.74 | 0.79 |
| TOTAL | 138 | 98.81c | 98.45% | 94.9-99.6% | -0.36 pts | $-24.72 | 0.57 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |
| $-50.36 | 97.4c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.33 | 99.6c | 99.8c | otros_cierre |  | Will "The Angry Birds Movie 3" 5-Day Opening Weekend Box Office be between 10m a |
| $44.42 | 98.8c | 98.5c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $48.29 | 97.3c | 93.0c | clima_cierre |  | Will it snow in Cleveland on New Year's Eve 2026? |
| $48.56 | 99.0c | 98.5c | clima_cierre |  | Will a hurricane make landfall in Hawaii before 2027? |
| $48.75 | 98.8c | 99.0c | deportes_ganador |  | Michigan Wolverines vs. Purdue Boilermakers (W) |
| $6.96 | 98.2c | 98.5c | deportes_ganador |  | Rider Broncs vs. Fairfield Stags (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 10113 | sin dato: 0 | abiertas: 2406 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 4873 | 54 | 99.03c | 99.30% | +0.28 pts | +0.04 a +0.51 | 34 |
| clima_cierre | tocadas | 2712 | 51 | 98.79c | 98.89% | +0.10 pts | -0.27 a +0.48 | 30 |
| cripto_cierre | todas | 3229 | 232 | 98.81c | 99.44% | +0.64 pts | +0.22 a +1.05 | 18 |
| cripto_cierre | tocadas | 2193 | 158 | 98.68c | 99.18% | +0.50 pts | -0.11 a +1.12 | 18 |
| deportes_ganador | todas | 476 | 168 | 98.47c | 99.58% | +1.11 pts | +0.53 a +1.70 | 2 |
| deportes_ganador | tocadas | 333 | 148 | 98.29c | 99.70% | +1.41 pts | +0.81 a +2.01 | 1 |
| otros_cierre | todas | 1535 | 82 | 98.86c | 99.67% | +0.82 pts | +0.15 a +1.49 | 5 |
| otros_cierre | tocadas | 1061 | 77 | 98.67c | 99.53% | +0.86 pts | -0.08 a +1.80 | 5 |
| TOTAL | todas | 10113 | 536 | 98.90c | 99.42% | +0.51 pts | +0.30 a +0.72 | 59 |
| TOTAL | tocadas | 6299 | 434 | 98.70c | 99.14% | +0.44 pts | +0.12 a +0.76 | 54 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.3c -> pago 0.0 | clima_cierre | Will the highest temperature in Madrid be 18°C or higher on December 29?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Shanghai be 9°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 17°C on December 29?
- 99.1c -> pago 0.0 | clima_cierre | Will the highest temperature in Paris be 11°C on December 25?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in New York City be between 52°F and 53°F on December 25?

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: -0.64 pts (IC95 -1.37 a +0.09; n=1571, 795 eventos, 32 perdidas)
- Conservadora: -0.76 pts (IC95 -1.55 a +0.03; n=1454, 752 eventos, 32 perdidas)
