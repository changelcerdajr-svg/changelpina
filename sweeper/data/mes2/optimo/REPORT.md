# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 11.1 de 28 | corridas: 272
- Capital inicial: $1,000.00 | valor actual: $989.92 | P&L: $-10.08 (-1.01%)
- Efectivo libre: $349.05 | en ordenes abiertas: $443.61 (9) | en posiciones: $196.68 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 419 colocadas, 64 llenadas, 121 tocadas sin llenarse (sorteo 30%), 225 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 10 | 98.43c | 89.58% | 59.6-98.2% | -8.84 pts | $-44.05 | 0.84 |
| cripto_cierre | 16 | 98.98c | 100.00% | 80.6-100.0% | +1.02 pts | $+8.28 | 0.21 |
| deportes_ganador | 21 | 98.11c | 100.00% | 84.5-100.0% | +1.89 pts | $+20.14 | 0.49 |
| otros_cierre | 13 | 99.18c | 100.00% | 77.2-100.0% | +0.82 pts | $+4.97 | 1.00 |
| TOTAL | 60 | 98.62c | 98.27% | 91.1-99.7% | -0.35 pts | $-10.66 | 0.58 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $48.93 | 97.9c | 99.4c | deportes_ganador |  | VMI Keydets vs. Virginia Tech Hokies |
| $49.28 | 99.7c | 99.7c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 21, 2026? |
| $49.19 | 99.8c | 99.9c | cripto_cierre |  | Will Bitcoin reach $51,000 on December 21? |
| $49.28 | 99.2c | 98.8c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 22? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4678 | abiertas: 485 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2186 | 99.00c | 99.04% | +0.04 pts | -0.37 a +0.44 | 21 |
| clima_cierre | tocadas | 1128 | 98.73c | 98.23% | -0.51 pts | -1.27 a +0.26 | 20 |
| cripto_cierre | todas | 1695 | 98.80c | 99.94% | +1.14 pts | +1.02 a +1.26 | 1 |
| cripto_cierre | tocadas | 1223 | 98.68c | 99.92% | +1.23 pts | +1.07 a +1.40 | 1 |
| deportes_ganador | todas | 296 | 98.42c | 99.32% | +0.90 pts | -0.04 a +1.83 | 2 |
| deportes_ganador | tocadas | 210 | 98.26c | 99.52% | +1.26 pts | +0.32 a +2.21 | 1 |
| otros_cierre | todas | 501 | 98.86c | 100.00% | +1.14 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 336 | 98.66c | 100.00% | +1.34 pts | +1.28 a +1.40 | 0 |
| TOTAL | todas | 4678 | 98.88c | 99.49% | +0.61 pts | +0.41 a +0.82 | 24 |
| TOTAL | tocadas | 2897 | 98.67c | 99.24% | +0.57 pts | +0.25 a +0.89 | 22 |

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

Aun no hay veredicto: van 60 operaciones cerradas en 11.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
