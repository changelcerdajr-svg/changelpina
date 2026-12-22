# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 11.9 de 28 | corridas: 293
- Capital inicial: $1,000.00 | valor actual: $992.06 | P&L: $-7.94 (-0.79%)
- Efectivo libre: $248.63 | en ordenes abiertas: $545.20 (11) | en posiciones: $197.95 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 474 colocadas, 71 llenadas, 154 tocadas sin llenarse (sorteo 30%), 238 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 10 | 98.43c | 89.58% | 59.6-98.2% | -8.84 pts | $-44.05 | 0.84 |
| cripto_cierre | 19 | 99.09c | 100.00% | 83.2-100.0% | +0.91 pts | $+8.68 | 0.23 |
| deportes_ganador | 22 | 98.10c | 100.00% | 85.1-100.0% | +1.90 pts | $+21.19 | 0.49 |
| otros_cierre | 16 | 99.21c | 100.00% | 80.6-100.0% | +0.79 pts | $+5.97 | 0.87 |
| TOTAL | 67 | 98.69c | 98.45% | 92.0-99.7% | -0.24 pts | $-8.21 | 0.56 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.28 | 99.2c | 99.8c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 22? |
| $49.54 | 98.4c | 98.4c | cripto_cierre |  | Silver (XAGUSD) Up or Down on December 22? |
| $49.57 | 99.4c | 99.4c | cripto_cierre |  | Will the next GPT Sol model (6.3+) be released on December 22, 2026? |
| $49.57 | 99.6c | 99.6c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 23? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5032 | abiertas: 552 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2365 | 99.00c | 99.07% | +0.07 pts | -0.32 a +0.45 | 22 |
| clima_cierre | tocadas | 1231 | 98.74c | 98.29% | -0.44 pts | -1.16 a +0.28 | 21 |
| cripto_cierre | todas | 1842 | 98.79c | 99.89% | +1.10 pts | +0.95 a +1.26 | 2 |
| cripto_cierre | tocadas | 1326 | 98.67c | 99.85% | +1.18 pts | +0.96 a +1.39 | 2 |
| deportes_ganador | todas | 310 | 98.41c | 99.35% | +0.94 pts | +0.05 a +1.83 | 2 |
| deportes_ganador | tocadas | 221 | 98.25c | 99.55% | +1.29 pts | +0.40 a +2.19 | 1 |
| otros_cierre | todas | 515 | 98.85c | 100.00% | +1.15 pts | +1.10 a +1.21 | 0 |
| otros_cierre | tocadas | 344 | 98.65c | 100.00% | +1.35 pts | +1.29 a +1.41 | 0 |
| TOTAL | todas | 5032 | 98.87c | 99.48% | +0.61 pts | +0.41 a +0.81 | 26 |
| TOTAL | tocadas | 3122 | 98.67c | 99.23% | +0.57 pts | +0.26 a +0.87 | 24 |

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

Aun no hay veredicto: van 67 operaciones cerradas en 11.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
