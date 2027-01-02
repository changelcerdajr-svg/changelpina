# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 22.2 de 28 | corridas: 577
- Dias efectivos (con datos para ver llenados): 17.6 de 22.2
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 312 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 185 corridas
- Capital inicial: $1,000.00 | valor actual: $977.61 | P&L: $-22.39 (-2.24%)
- Efectivo libre: $248.03 | en ordenes abiertas: $488.79 (12) | en posiciones: $240.47 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 873 colocadas, 146 llenadas, 325 tocadas sin llenarse (sorteo 30%), 390 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 30 | 98.96c | 96.54% | 83.3-99.4% | -2.42 pts | $-36.32 | 0.90 |
| cripto_cierre | 41 | 99.02c | 97.39% | 87.4-99.6% | -1.63 pts | $-32.54 | 0.18 |
| deportes_ganador | 43 | 98.21c | 100.00% | 91.8-100.0% | +1.79 pts | $+35.41 | 0.57 |
| otros_cierre | 27 | 99.18c | 100.00% | 87.5-100.0% | +0.82 pts | $+10.74 | 0.79 |
| TOTAL | 141 | 98.80c | 98.47% | 95.0-99.6% | -0.33 pts | $-22.70 | 0.57 |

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
| $48.29 | 97.3c | 98.5c | clima_cierre |  | Will it snow in Cleveland on New Year's Eve 2026? |
| $48.56 | 99.0c | 98.5c | clima_cierre |  | Will a hurricane make landfall in Hawaii before 2027? |
| $48.87 | 99.7c | 99.8c | clima_cierre |  | Will the lowest 2026 Great Salt Lake elevation be 4,189.3 or 4,189.4 ft? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 12282 | sin dato: 0 | abiertas: 728 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5135 | 56 | 99.03c | 99.26% | +0.23 pts | -0.00 a +0.47 | 38 |
| clima_cierre | tocadas | 2857 | 54 | 98.79c | 98.81% | +0.02 pts | -0.37 a +0.41 | 34 |
| cripto_cierre | todas | 3977 | 249 | 98.89c | 99.52% | +0.63 pts | +0.29 a +0.97 | 19 |
| cripto_cierre | tocadas | 2435 | 171 | 98.69c | 99.22% | +0.53 pts | -0.04 a +1.09 | 19 |
| deportes_ganador | todas | 566 | 173 | 98.60c | 99.65% | +1.05 pts | +0.53 a +1.56 | 2 |
| deportes_ganador | tocadas | 371 | 153 | 98.37c | 99.73% | +1.36 pts | +0.81 a +1.91 | 1 |
| otros_cierre | todas | 2604 | 87 | 99.01c | 99.73% | +0.72 pts | +0.22 a +1.22 | 7 |
| otros_cierre | tocadas | 1429 | 82 | 98.73c | 99.58% | +0.85 pts | +0.16 a +1.54 | 6 |
| TOTAL | todas | 12282 | 565 | 98.96c | 99.46% | +0.50 pts | +0.32 a +0.68 | 66 |
| TOTAL | tocadas | 7092 | 460 | 98.72c | 99.15% | +0.43 pts | +0.14 a +0.72 | 60 |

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
