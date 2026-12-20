# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 9.8 de 28 | corridas: 236
- Capital inicial: $1,000.00 | valor actual: $653.60 | P&L: $-346.40 (-34.64%)
- Efectivo libre: $458.56 | en ordenes abiertas: $0.00 (0) | en posiciones: $194.97 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 365 colocadas, 118 llenadas, 129 tocadas sin llenarse (sorteo 30%), 113 expiradas

**SIMULACION DETENIDA: la perdida acumulada llego al 30%.**

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 31 | 99.04c | 90.25% | 75.1-96.7% | -8.79 pts | $-212.59 | 0.10 |
| deportes_previo | 55 | 97.61c | 94.40% | 85.1-98.1% | -3.21 pts | $-133.46 | 0.18 |
| otros_cierre | 25 | 99.77c | 100.00% | 86.7-100.0% | +0.23 pts | $+4.25 | 0.34 |
| post_fin_90_97 | 3 | 94.54c | 83.70% | 20.8-93.9% | -10.85 pts | $-4.67 | 0.36 |
| TOTAL | 114 | 98.48c | 94.40% | 87.9-97.0% | -4.08 pts | $-346.47 | 0.20 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-88.52 | 97.3c | 0.0 | deportes_previo | Spread: Barletta Calcio (-2.5) |
| $-80.44 | 96.9c | 0.0 | cripto_cierre | Bitcoin Up or Down - December 19, 12:30PM-12:45PM ET |
| $-43.89 | 98.2c | 0.0 | cripto_cierre | XRP Up or Down - December 20, 4:00AM-4:05AM ET |
| $-39.83 | 97.6c | 0.0 | deportes_previo | Arema FC vs. Persib Bandung: O/U 6.5 |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $35.82 | 99.7c | 99.2c | otros_cierre |  | Will the next Meta Muse Spark model be released on December 18, 2026? |
| $51.06 | 99.8c | 99.8c | otros_cierre |  | Will "Dune: Part Three" Opening Weekend Box Office be less than 70m? |
| $73.51 | 99.7c | 99.9c | otros_cierre |  | Will "Avengers: Doomsday" Opening Weekend Box Office be between 300m and 340m? |
| $34.57 | 99.2c | 99.6c | otros_cierre |  | Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 12419 | abiertas: 2031 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 3338 | 98.91c | 98.68% | -0.23 pts | -0.61 a +0.15 | 44 |
| clima_cierre | tocadas | 3159 | 98.94c | 98.61% | -0.33 pts | -0.74 a +0.07 | 44 |
| cripto_cierre | todas | 1856 | 98.64c | 98.98% | +0.34 pts | -0.12 a +0.79 | 19 |
| cripto_cierre | tocadas | 1685 | 98.73c | 98.87% | +0.14 pts | -0.36 a +0.64 | 19 |
| deportes_previo | todas | 5959 | 97.92c | 97.21% | -0.71 pts | -1.12 a -0.29 | 167 |
| deportes_previo | tocadas | 5805 | 97.95c | 97.21% | -0.74 pts | -1.16 a -0.32 | 163 |
| otros_cierre | todas | 1217 | 99.15c | 98.69% | -0.47 pts | -1.10 a +0.17 | 16 |
| otros_cierre | tocadas | 1166 | 99.15c | 98.63% | -0.52 pts | -1.18 a +0.15 | 16 |
| post_fin_90_97 | todas | 49 | 93.91c | 95.92% | +2.00 pts | -3.59 a +7.60 | 2 |
| post_fin_90_97 | tocadas | 46 | 93.89c | 95.65% | +1.76 pts | -4.19 a +7.72 | 2 |
| TOTAL | todas | 12419 | 98.40c | 98.01% | -0.39 pts | -0.63 a -0.14 | 248 |
| TOTAL | tocadas | 11861 | 98.43c | 97.95% | -0.48 pts | -0.73 a -0.22 | 244 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-32.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $275 on December 17?
- 99.7c -> pago 0.0 | deportes_previo | tocada | Games Total: O/U 4.5
- 99.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Tel Aviv be 14°C on December 16?
- 99.4c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 99.4c -> pago 0.0 | otros_cierre | tocada | Will NVIDIA (NVDA) close at $140-$145 on the final day of trading of the week of Dec 14 – 
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: AD Alcorcon (-3.5)
- 99.3c -> pago 0.0 | clima_cierre | tocada | Will the lowest temperature in Hong Kong be 19°C on December 17?

## Veredicto

Aun no hay veredicto: van 114 operaciones cerradas en 9.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
