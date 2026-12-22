# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 11.2 de 28 | corridas: 274
- Capital inicial: $1,000.00 | valor actual: $990.49 | P&L: $-9.51 (-0.95%)
- Efectivo libre: $349.10 | en ordenes abiertas: $493.54 (10) | en posiciones: $147.75 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 422 colocadas, 64 llenadas, 122 tocadas sin llenarse (sorteo 30%), 226 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 10 | 98.43c | 89.58% | 59.6-98.2% | -8.84 pts | $-44.05 | 0.84 |
| cripto_cierre | 16 | 98.98c | 100.00% | 80.6-100.0% | +1.02 pts | $+8.28 | 0.21 |
| deportes_ganador | 22 | 98.10c | 100.00% | 85.1-100.0% | +1.90 pts | $+21.19 | 0.49 |
| otros_cierre | 13 | 99.18c | 100.00% | 77.2-100.0% | +0.82 pts | $+4.97 | 1.00 |
| TOTAL | 61 | 98.61c | 98.29% | 91.3-99.7% | -0.31 pts | $-9.61 | 0.58 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.28 | 99.7c | 99.7c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 21, 2026? |
| $49.19 | 99.8c | 99.9c | cripto_cierre |  | Will Bitcoin reach $51,000 on December 21? |
| $49.28 | 99.2c | 99.4c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 22? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4726 | abiertas: 461 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2209 | 99.00c | 99.00% | +0.00 pts | -0.41 a +0.42 | 22 |
| clima_cierre | tocadas | 1143 | 98.73c | 98.16% | -0.57 pts | -1.34 a +0.21 | 21 |
| cripto_cierre | todas | 1708 | 98.80c | 99.94% | +1.14 pts | +1.02 a +1.27 | 1 |
| cripto_cierre | tocadas | 1233 | 98.69c | 99.92% | +1.23 pts | +1.07 a +1.40 | 1 |
| deportes_ganador | todas | 303 | 98.42c | 99.34% | +0.92 pts | +0.01 a +1.83 | 2 |
| deportes_ganador | tocadas | 215 | 98.26c | 99.53% | +1.28 pts | +0.36 a +2.20 | 1 |
| otros_cierre | todas | 506 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 338 | 98.66c | 100.00% | +1.34 pts | +1.28 a +1.40 | 0 |
| TOTAL | todas | 4726 | 98.87c | 99.47% | +0.60 pts | +0.39 a +0.80 | 25 |
| TOTAL | tocadas | 2929 | 98.67c | 99.21% | +0.55 pts | +0.23 a +0.87 | 23 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.7c -> pago 0.0 | deportes_ganador | tocada | Chattanooga Mocs vs. Alabama Crimson Tide (W)
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?

## Veredicto

Aun no hay veredicto: van 61 operaciones cerradas en 11.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
