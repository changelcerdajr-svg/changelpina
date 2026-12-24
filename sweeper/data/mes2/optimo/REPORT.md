# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 13.9 de 28 | corridas: 348
- Capital inicial: $1,000.00 | valor actual: $1,001.68 | P&L: $+1.68 (+0.17%)
- Efectivo libre: $205.14 | en ordenes abiertas: $546.64 (11) | en posiciones: $249.51 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 564 colocadas, 88 llenadas, 199 tocadas sin llenarse (sorteo 30%), 266 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 14 | 98.57c | 92.60% | 68.5-98.7% | -5.97 pts | $-41.88 | 0.85 |
| cripto_cierre | 25 | 99.04c | 100.00% | 86.7-100.0% | +0.96 pts | $+12.05 | 0.20 |
| deportes_ganador | 24 | 98.09c | 100.00% | 86.2-100.0% | +1.91 pts | $+23.32 | 0.48 |
| otros_cierre | 20 | 99.18c | 100.00% | 83.9-100.0% | +0.82 pts | $+7.79 | 0.76 |
| TOTAL | 83 | 98.72c | 98.75% | 93.5-99.8% | +0.04 pts | $+1.28 | 0.52 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.90 | 99.3c | 99.7c | clima_cierre |  | Will the highest temperature in Warsaw be 7°C on December 24? |
| $50.09 | 98.4c | 98.4c | otros_cierre |  | Will US Dollar Index (DXY) hit (HIGH) 107.00 Week of December 21 2026? |
| $49.74 | 98.4c | 99.0c | deportes_ganador |  | C.J. Stroud: 2+ Touchdowns |
| $50.01 | 99.2c | 99.1c | deportes_ganador |  | Exact Margin: Tie |
| $49.77 | 99.6c | 99.6c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 24, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5885 | abiertas: 650 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2818 | 99.01c | 99.11% | +0.11 pts | -0.24 a +0.45 | 25 |
| clima_cierre | tocadas | 1523 | 98.75c | 98.42% | -0.33 pts | -0.95 a +0.30 | 24 |
| cripto_cierre | todas | 2110 | 98.78c | 99.62% | +0.84 pts | +0.58 a +1.10 | 8 |
| cripto_cierre | tocadas | 1498 | 98.67c | 99.47% | +0.80 pts | +0.43 a +1.17 | 8 |
| deportes_ganador | todas | 341 | 98.39c | 99.41% | +1.02 pts | +0.21 a +1.84 | 2 |
| deportes_ganador | tocadas | 248 | 98.24c | 99.60% | +1.35 pts | +0.55 a +2.15 | 1 |
| otros_cierre | todas | 616 | 98.86c | 100.00% | +1.14 pts | +1.09 a +1.19 | 0 |
| otros_cierre | tocadas | 416 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.38 | 0 |
| TOTAL | todas | 5885 | 98.87c | 99.41% | +0.53 pts | +0.33 a +0.73 | 35 |
| TOTAL | tocadas | 3685 | 98.67c | 99.10% | +0.43 pts | +0.13 a +0.74 | 33 |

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

Aun no hay veredicto: van 83 operaciones cerradas en 13.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
