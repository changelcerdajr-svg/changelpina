# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 8.3 de 28 | corridas: 196
- Capital inicial: $1,000.00 | valor actual: $973.64 | P&L: $-26.36 (-2.64%)
- Efectivo libre: $295.16 | en ordenes abiertas: $486.66 (11) | en posiciones: $191.89 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 313 colocadas, 39 llenadas, 73 tocadas sin llenarse (sorteo 30%), 190 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 3 | 97.55c | 64.90% | 20.8-93.9% | -32.65 pts | $-48.23 | 0.61 |
| cripto_cierre | 9 | 98.98c | 100.00% | 70.1-100.0% | +1.02 pts | $+4.71 | 0.24 |
| deportes_ganador | 14 | 98.16c | 100.00% | 78.5-100.0% | +1.84 pts | $+13.26 | 0.45 |
| otros_cierre | 9 | 99.13c | 100.00% | 70.1-100.0% | +0.87 pts | $+3.97 | 0.51 |
| TOTAL | 35 | 98.57c | 97.11% | 85.5-99.5% | -1.46 pts | $-26.30 | 0.42 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $48.56 | 98.3c | 99.4c | clima_cierre |  | Will the highest temperature in London be 9°C on December 19? |
| $48.63 | 99.1c | 98.0c | clima_cierre |  | Will the highest temperature in Warsaw be 7°C on December 19? |
| $45.99 | 97.4c | 97.3c | deportes_ganador |  | Will Boluspor win on 2026-12-19? |
| $48.71 | 97.4c | 97.4c | deportes_ganador |  | North Carolina Central Eagles vs. Florida International Golden Panthers (W) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3484 | abiertas: 428 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1545 | 98.97c | 98.90% | -0.07 pts | -0.58 a +0.45 | 17 |
| clima_cierre | tocadas | 785 | 98.68c | 97.96% | -0.72 pts | -1.70 a +0.27 | 16 |
| cripto_cierre | todas | 1307 | 98.80c | 99.92% | +1.12 pts | +0.96 a +1.28 | 1 |
| cripto_cierre | tocadas | 966 | 98.70c | 99.90% | +1.20 pts | +0.99 a +1.41 | 1 |
| deportes_ganador | todas | 205 | 98.41c | 99.51% | +1.10 pts | +0.15 a +2.05 | 1 |
| deportes_ganador | tocadas | 153 | 98.28c | 100.00% | +1.72 pts | +1.60 a +1.84 | 0 |
| otros_cierre | todas | 427 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 291 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| TOTAL | todas | 3484 | 98.86c | 99.45% | +0.60 pts | +0.35 a +0.84 | 19 |
| TOTAL | tocadas | 2195 | 98.66c | 99.23% | +0.57 pts | +0.20 a +0.93 | 17 |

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

Aun no hay veredicto: van 35 operaciones cerradas en 8.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
