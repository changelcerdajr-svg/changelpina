# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 8.7 de 28 | corridas: 206
- Capital inicial: $1,000.00 | valor actual: $975.19 | P&L: $-24.81 (-2.48%)
- Efectivo libre: $196.48 | en ordenes abiertas: $584.74 (13) | en posiciones: $194.61 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 332 colocadas, 41 llenadas, 80 tocadas sin llenarse (sorteo 30%), 198 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 3 | 97.55c | 64.90% | 20.8-93.9% | -32.65 pts | $-48.23 | 0.61 |
| cripto_cierre | 10 | 98.90c | 100.00% | 72.2-100.0% | +1.10 pts | $+5.60 | 0.22 |
| deportes_ganador | 15 | 98.11c | 100.00% | 79.6-100.0% | +1.89 pts | $+14.48 | 0.45 |
| otros_cierre | 9 | 99.13c | 100.00% | 70.1-100.0% | +0.87 pts | $+3.97 | 0.51 |
| TOTAL | 37 | 98.53c | 97.26% | 86.2-99.5% | -1.28 pts | $-24.18 | 0.42 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $48.56 | 98.3c | 99.4c | clima_cierre |  | Will the highest temperature in London be 9°C on December 19? |
| $48.63 | 99.1c | 98.2c | clima_cierre |  | Will the highest temperature in Warsaw be 7°C on December 19? |
| $48.71 | 97.4c | 94.5c | deportes_ganador |  | North Carolina Central Eagles vs. Florida International Golden Panthers (W) |
| $48.71 | 98.6c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,500 on December 19? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3613 | abiertas: 564 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1652 | 98.97c | 98.91% | -0.06 pts | -0.56 a +0.44 | 18 |
| clima_cierre | tocadas | 841 | 98.68c | 97.98% | -0.71 pts | -1.65 a +0.24 | 17 |
| cripto_cierre | todas | 1326 | 98.80c | 99.92% | +1.12 pts | +0.96 a +1.28 | 1 |
| cripto_cierre | tocadas | 973 | 98.70c | 99.90% | +1.20 pts | +0.99 a +1.41 | 1 |
| deportes_ganador | todas | 206 | 98.41c | 99.51% | +1.11 pts | +0.16 a +2.06 | 1 |
| deportes_ganador | tocadas | 154 | 98.27c | 100.00% | +1.73 pts | +1.61 a +1.84 | 0 |
| otros_cierre | todas | 429 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 292 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| TOTAL | todas | 3613 | 98.86c | 99.45% | +0.58 pts | +0.34 a +0.82 | 20 |
| TOTAL | tocadas | 2260 | 98.66c | 99.20% | +0.54 pts | +0.18 a +0.91 | 18 |

Peores casos del registro sombra:

- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Seoul (Incheon) be 7°C on December 18?
- 98.3c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Munich be 2°C on December 18?
- 98.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Buenos Aires be 32°C on December 17?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?

## Veredicto

Aun no hay veredicto: van 37 operaciones cerradas en 8.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
