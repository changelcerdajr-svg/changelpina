# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 5.3 de 28 | corridas: 114
- Capital inicial: $1,000.00 | valor actual: $1,021.31 | P&L: $+21.31 (+2.13%)
- Efectivo libre: $0.00 | en ordenes abiertas: $711.27 (9) | en posiciones: $310.90 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 121 colocadas, 20 llenadas, 24 tocadas sin llenarse (sorteo 30%), 68 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 5 | 99.60c | 100.00% | 56.6-100.0% | +0.40 pts | $+2.02 | 0.04 |
| deportes_previo | 7 | 97.31c | 100.00% | 64.6-100.0% | +2.69 pts | $+19.53 | 0.12 |
| otros_cierre | 4 | 99.80c | 100.00% | 51.0-100.0% | +0.20 pts | $+0.62 | 0.11 |
| TOTAL | 16 | 98.58c | 100.00% | 80.6-100.0% | +1.42 pts | $+22.17 | 0.09 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $6.27 | 96.9c | 96.9c | post_fin_90_97 |  | Spread: Buffalo (-8.5) |
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $101.25 | 99.8c | 99.3c | otros_cierre |  | Next Gemini Hydrogen (4.1+) released by December 15, 2026? |
| $102.13 | 97.5c | 97.5c | deportes_previo |  | Spread: Gamba Ōsaka (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6246 | abiertas: 1751 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1529 | 98.84c | 98.76% | -0.08 pts | -0.63 a +0.47 | 19 |
| clima_cierre | tocadas | 1445 | 98.87c | 98.69% | -0.19 pts | -0.77 a +0.39 | 19 |
| cripto_cierre | todas | 959 | 98.69c | 99.58% | +0.89 pts | +0.48 a +1.31 | 4 |
| cripto_cierre | tocadas | 883 | 98.77c | 99.55% | +0.78 pts | +0.33 a +1.23 | 4 |
| deportes_previo | todas | 3115 | 97.92c | 96.73% | -1.19 pts | -1.81 a -0.57 | 102 |
| deportes_previo | tocadas | 3058 | 97.95c | 96.73% | -1.22 pts | -1.84 a -0.59 | 100 |
| otros_cierre | todas | 621 | 99.25c | 99.52% | +0.27 pts | -0.28 a +0.81 | 3 |
| otros_cierre | tocadas | 594 | 99.25c | 99.49% | +0.24 pts | -0.32 a +0.81 | 3 |
| post_fin_90_97 | todas | 22 | 94.21c | 95.45% | +1.25 pts | -7.76 a +10.26 | 1 |
| post_fin_90_97 | tocadas | 20 | 94.23c | 95.00% | +0.77 pts | -9.13 a +10.67 | 1 |
| TOTAL | todas | 6246 | 98.38c | 97.93% | -0.45 pts | -0.80 a -0.10 | 129 |
| TOTAL | tocadas | 6000 | 98.41c | 97.88% | -0.52 pts | -0.88 a -0.16 | 127 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-32.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.4c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 99.3c -> pago 0.0 | deportes_previo | tocada | Spread: AD Alcorcon (-3.5)
- 99.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.9c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.9c -> pago 0.0 | cripto_cierre | tocada | BNB Up or Down - December 10, 7:10PM-7:15PM ET
- 98.9c -> pago 0.0 | deportes_previo | tocada | Kevin Durant: Assists O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Gui Santos: Assists O/U 5.5

## Veredicto

Aun no hay veredicto: van 16 operaciones cerradas en 5.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
