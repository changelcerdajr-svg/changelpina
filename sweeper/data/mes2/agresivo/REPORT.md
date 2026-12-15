# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 4.7 de 28 | corridas: 99
- Capital inicial: $1,000.00 | valor actual: $1,000.00 | P&L: $+0.00 (+0.00%)
- Efectivo libre: $0.00 | en ordenes abiertas: $600.00 (6) | en posiciones: $400.00 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 81 colocadas, 4 llenadas, 4 tocadas sin llenarse (sorteo 30%), 67 expiradas

## Operaciones cerradas: pago real contra precio pagado

Todavia no hay operaciones cerradas.

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $100.00 | 96.9c | 96.9c | deportes_previo |  | Spread: Puskas Akademia FC Felcsut (-1.5) |
| $100.00 | 97.4c | 97.4c | deportes_previo |  | Northern Colorado Bears vs. Stanford Cardinal |
| $100.00 | 99.8c | 99.8c | cripto_cierre |  | BNB Up or Down - December 14, 8:00PM-12:00AM ET |
| $100.00 | 99.6c | 99.6c | cripto_cierre |  | Solana Up or Down - December 14, 8:00PM-12:00AM ET |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5441 | abiertas: 1593 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1251 | 98.85c | 98.72% | -0.13 pts | -0.74 a +0.49 | 16 |
| clima_cierre | tocadas | 1176 | 98.88c | 98.64% | -0.25 pts | -0.90 a +0.41 | 16 |
| cripto_cierre | todas | 823 | 98.71c | 99.51% | +0.80 pts | +0.32 a +1.29 | 4 |
| cripto_cierre | tocadas | 749 | 98.80c | 99.47% | +0.67 pts | +0.14 a +1.20 | 4 |
| deportes_previo | todas | 2886 | 97.90c | 96.57% | -1.33 pts | -1.99 a -0.67 | 99 |
| deportes_previo | tocadas | 2832 | 97.93c | 96.57% | -1.35 pts | -2.02 a -0.69 | 97 |
| otros_cierre | todas | 461 | 99.34c | 99.35% | +0.01 pts | -0.72 a +0.74 | 3 |
| otros_cierre | tocadas | 444 | 99.32c | 99.32% | +0.00 pts | -0.75 a +0.76 | 3 |
| post_fin_90_97 | todas | 20 | 94.23c | 95.00% | +0.77 pts | -9.14 a +10.68 | 1 |
| post_fin_90_97 | tocadas | 18 | 94.26c | 94.44% | +0.19 pts | -10.81 a +11.19 | 1 |
| TOTAL | todas | 5441 | 98.35c | 97.74% | -0.61 pts | -1.00 a -0.22 | 123 |
| TOTAL | tocadas | 5219 | 98.37c | 97.68% | -0.69 pts | -1.10 a -0.29 | 121 |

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

Aun no hay veredicto: van 0 operaciones cerradas en 4.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
