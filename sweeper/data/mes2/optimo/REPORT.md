# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 12.2 de 28 | corridas: 302
- Capital inicial: $1,000.00 | valor actual: $993.13 | P&L: $-6.87 (-0.69%)
- Efectivo libre: $299.76 | en ordenes abiertas: $446.30 (9) | en posiciones: $247.94 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 494 colocadas, 75 llenadas, 170 tocadas sin llenarse (sorteo 30%), 240 expiradas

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
| $49.62 | 99.6c | 99.6c | cripto_cierre |  | Will Ethereum reach $1,750 on December 22? |
| $49.57 | 99.6c | 99.5c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 23? |
| $49.65 | 98.5c | 98.5c | clima_cierre |  | Will the highest temperature in London be 14°C on December 23? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5170 | abiertas: 461 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2427 | 99.00c | 99.09% | +0.09 pts | -0.28 a +0.47 | 22 |
| clima_cierre | tocadas | 1260 | 98.73c | 98.33% | -0.40 pts | -1.10 a +0.31 | 21 |
| cripto_cierre | todas | 1866 | 98.78c | 99.73% | +0.95 pts | +0.71 a +1.19 | 5 |
| cripto_cierre | tocadas | 1340 | 98.67c | 99.63% | +0.96 pts | +0.63 a +1.29 | 5 |
| deportes_ganador | todas | 333 | 98.41c | 99.40% | +0.99 pts | +0.16 a +1.82 | 2 |
| deportes_ganador | tocadas | 241 | 98.27c | 99.59% | +1.32 pts | +0.50 a +2.14 | 1 |
| otros_cierre | todas | 544 | 98.86c | 100.00% | +1.14 pts | +1.09 a +1.19 | 0 |
| otros_cierre | tocadas | 363 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| TOTAL | todas | 5170 | 98.87c | 99.44% | +0.57 pts | +0.37 a +0.77 | 29 |
| TOTAL | tocadas | 3204 | 98.66c | 99.16% | +0.49 pts | +0.18 a +0.81 | 27 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.8c -> pago 0.0 | cripto_cierre | tocada | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.7c -> pago 0.0 | deportes_ganador | tocada | Chattanooga Mocs vs. Alabama Crimson Tide (W)
- 98.6c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin reach $49,000 on December 22?

## Veredicto

Aun no hay veredicto: van 70 operaciones cerradas en 12.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
