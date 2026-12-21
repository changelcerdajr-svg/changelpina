# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 10.5 de 28 | corridas: 257
- Capital inicial: $1,000.00 | valor actual: $653.65 | P&L: $-346.35 (-34.63%)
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
| $34.57 | 99.2c | 99.8c | otros_cierre |  | Will "Avengers: Doomsday" Opening Weekend Box Office be at least 400m? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 13693 | abiertas: 757 | abiertas mas de 7 dias despues de su fecha de fin: 4

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 3653 | 98.92c | 98.71% | -0.21 pts | -0.57 a +0.16 | 47 |
| clima_cierre | tocadas | 3457 | 98.95c | 98.64% | -0.31 pts | -0.69 a +0.07 | 47 |
| cripto_cierre | todas | 1998 | 98.65c | 99.00% | +0.35 pts | -0.08 a +0.79 | 20 |
| cripto_cierre | tocadas | 1798 | 98.75c | 98.89% | +0.14 pts | -0.34 a +0.62 | 20 |
| deportes_previo | todas | 6719 | 97.90c | 97.34% | -0.56 pts | -0.94 a -0.18 | 180 |
| deportes_previo | tocadas | 6547 | 97.93c | 97.33% | -0.60 pts | -0.99 a -0.21 | 176 |
| otros_cierre | todas | 1266 | 99.16c | 98.74% | -0.42 pts | -1.04 a +0.19 | 16 |
| otros_cierre | tocadas | 1206 | 99.15c | 98.67% | -0.48 pts | -1.12 a +0.17 | 16 |
| post_fin_90_97 | todas | 57 | 94.01c | 96.49% | +2.48 pts | -2.34 a +7.30 | 2 |
| post_fin_90_97 | tocadas | 53 | 94.05c | 96.23% | +2.18 pts | -3.00 a +7.35 | 2 |
| TOTAL | todas | 13693 | 98.38c | 98.07% | -0.31 pts | -0.54 a -0.08 | 265 |
| TOTAL | tocadas | 13061 | 98.41c | 98.01% | -0.40 pts | -0.64 a -0.16 | 261 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-32.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $275 on December 17?
- 99.8c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.7c -> pago 0.0 | deportes_previo | tocada | Games Total: O/U 4.5
- 99.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Tel Aviv be 14°C on December 16?
- 99.4c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 99.4c -> pago 0.0 | otros_cierre | tocada | Will NVIDIA (NVDA) close at $140-$145 on the final day of trading of the week of Dec 14 – 
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: AD Alcorcon (-3.5)

## Veredicto

Aun no hay veredicto: van 114 operaciones cerradas en 10.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
