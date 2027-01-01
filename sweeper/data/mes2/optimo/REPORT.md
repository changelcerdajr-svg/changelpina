# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 21.3 de 28 | corridas: 552
- Dias efectivos (con datos para ver llenados): 16.7 de 21.3
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 242 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 160 corridas
- Capital inicial: $1,000.00 | valor actual: $975.95 | P&L: $-24.05 (-2.41%)
- Efectivo libre: $242.84 | en ordenes abiertas: $436.47 (10) | en posiciones: $295.97 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 843 colocadas, 145 llenadas, 314 tocadas sin llenarse (sorteo 30%), 374 expiradas, 0 sin dato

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
| $44.42 | 98.8c | 99.0c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $48.29 | 97.3c | 98.5c | clima_cierre |  | Will it snow in Cleveland on New Year's Eve 2026? |
| $48.56 | 99.0c | 98.5c | clima_cierre |  | Will a hurricane make landfall in Hawaii before 2027? |
| $48.66 | 97.4c | 97.4c | cripto_cierre |  | Solana Up or Down - January 1, 2:00AM-2:05AM ET |
| $48.75 | 98.8c | 99.0c | deportes_ganador |  | Michigan Wolverines vs. Purdue Boilermakers (W) |
| $6.96 | 98.2c | 99.0c | deportes_ganador |  | Rider Broncs vs. Fairfield Stags (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 11313 | sin dato: 0 | abiertas: 1262 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 4936 | 54 | 99.03c | 99.29% | +0.26 pts | +0.03 a +0.50 | 35 |
| clima_cierre | tocadas | 2748 | 52 | 98.79c | 98.87% | +0.08 pts | -0.30 a +0.46 | 31 |
| cripto_cierre | todas | 3718 | 233 | 98.88c | 99.52% | +0.63 pts | +0.27 a +0.99 | 18 |
| cripto_cierre | tocadas | 2306 | 160 | 98.69c | 99.22% | +0.53 pts | -0.06 a +1.12 | 18 |
| deportes_ganador | todas | 538 | 170 | 98.57c | 99.63% | +1.06 pts | +0.53 a +1.59 | 2 |
| deportes_ganador | tocadas | 355 | 150 | 98.34c | 99.72% | +1.38 pts | +0.81 a +1.94 | 1 |
| otros_cierre | todas | 2121 | 82 | 98.97c | 99.76% | +0.79 pts | +0.23 a +1.35 | 5 |
| otros_cierre | tocadas | 1246 | 77 | 98.71c | 99.60% | +0.89 pts | +0.09 a +1.69 | 5 |
| TOTAL | todas | 11313 | 539 | 98.95c | 99.47% | +0.52 pts | +0.33 a +0.71 | 60 |
| TOTAL | tocadas | 6655 | 439 | 98.71c | 99.17% | +0.46 pts | +0.15 a +0.76 | 55 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.3c -> pago 0.0 | clima_cierre | Will the highest temperature in Madrid be 18°C or higher on December 29?
- 99.3c -> pago 0.0 | clima_cierre | Will the highest temperature in New York City be between 48°F and 49°F on December 31?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Shanghai be 9°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 17°C on December 29?
- 99.1c -> pago 0.0 | clima_cierre | Will the highest temperature in Paris be 11°C on December 25?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 11°C on December 21?

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: -0.64 pts (IC95 -1.37 a +0.09; n=1571, 795 eventos, 32 perdidas)
- Conservadora: -0.76 pts (IC95 -1.55 a +0.03; n=1454, 752 eventos, 32 perdidas)
