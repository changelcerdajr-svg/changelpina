# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 12.1 de 28 | corridas: 300
- Capital inicial: $1,000.00 | valor actual: $992.86 | P&L: $-7.14 (-0.71%)
- Efectivo libre: $250.30 | en ordenes abiertas: $595.03 (12) | en posiciones: $148.68 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 492 colocadas, 73 llenadas, 168 tocadas sin llenarse (sorteo 30%), 239 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 11 | 98.50c | 90.54% | 62.3-98.4% | -7.96 pts | $-43.65 | 0.85 |
| cripto_cierre | 21 | 99.01c | 100.00% | 84.5-100.0% | +0.99 pts | $+10.50 | 0.21 |
| deportes_ganador | 22 | 98.10c | 100.00% | 85.1-100.0% | +1.90 pts | $+21.19 | 0.49 |
| otros_cierre | 16 | 99.21c | 100.00% | 80.6-100.0% | +0.79 pts | $+5.97 | 0.87 |
| TOTAL | 70 | 98.68c | 98.52% | 92.3-99.7% | -0.17 pts | $-6.00 | 0.55 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.54 | 98.5c | 99.6c | deportes_ganador |  | La Salle Explorers vs. BYU Cougars |
| $49.57 | 99.4c | 96.7c | cripto_cierre |  | Will the next GPT Sol model (6.3+) be released on December 22, 2026? |
| $49.57 | 99.6c | 99.0c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 23? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5110 | abiertas: 504 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2419 | 99.00c | 99.09% | +0.09 pts | -0.29 a +0.46 | 22 |
| clima_cierre | tocadas | 1257 | 98.73c | 98.33% | -0.40 pts | -1.11 a +0.30 | 21 |
| cripto_cierre | todas | 1849 | 98.79c | 99.89% | +1.10 pts | +0.95 a +1.26 | 2 |
| cripto_cierre | tocadas | 1329 | 98.67c | 99.85% | +1.18 pts | +0.96 a +1.39 | 2 |
| deportes_ganador | todas | 321 | 98.42c | 99.38% | +0.96 pts | +0.09 a +1.82 | 2 |
| deportes_ganador | tocadas | 230 | 98.27c | 99.57% | +1.29 pts | +0.43 a +2.15 | 1 |
| otros_cierre | todas | 521 | 98.85c | 100.00% | +1.15 pts | +1.10 a +1.21 | 0 |
| otros_cierre | tocadas | 346 | 98.65c | 100.00% | +1.35 pts | +1.29 a +1.41 | 0 |
| TOTAL | todas | 5110 | 98.87c | 99.49% | +0.62 pts | +0.42 a +0.81 | 26 |
| TOTAL | tocadas | 3162 | 98.66c | 99.24% | +0.58 pts | +0.27 a +0.88 | 24 |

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

Aun no hay veredicto: van 70 operaciones cerradas en 12.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
