# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 4.7 de 28 | corridas: 100
- Capital inicial: $1,000.00 | valor actual: $1,006.47 | P&L: $+6.47 (+0.65%)
- Efectivo libre: $1.94 | en ordenes abiertas: $704.53 (7) | en posiciones: $300.00 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 88 colocadas, 7 llenadas, 7 tocadas sin llenarse (sorteo 30%), 67 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 2 | 99.70c | 100.00% | 34.2-100.0% | +0.30 pts | $+0.60 | 0.04 |
| deportes_previo | 2 | 97.15c | 100.00% | 34.2-100.0% | +2.85 pts | $+5.87 | 0.04 |
| TOTAL | 4 | 98.42c | 100.00% | 51.0-100.0% | +1.58 pts | $+6.47 | 0.04 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $100.00 | 99.8c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be between $38,000 and $40,000 on December 15? |
| $100.00 | 96.8c | 96.8c | deportes_previo |  | Spread: Zamora CF (-1.5) |
| $100.00 | 99.3c | 99.3c | deportes_previo |  | Spread: Zamora CF (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5553 | abiertas: 1703 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1323 | 98.84c | 98.79% | -0.05 pts | -0.63 a +0.54 | 16 |
| clima_cierre | tocadas | 1246 | 98.87c | 98.72% | -0.16 pts | -0.78 a +0.46 | 16 |
| cripto_cierre | todas | 835 | 98.70c | 99.52% | +0.82 pts | +0.34 a +1.29 | 4 |
| cripto_cierre | tocadas | 761 | 98.79c | 99.47% | +0.69 pts | +0.17 a +1.21 | 4 |
| deportes_previo | todas | 2908 | 97.89c | 96.60% | -1.30 pts | -1.95 a -0.64 | 99 |
| deportes_previo | tocadas | 2854 | 97.92c | 96.60% | -1.32 pts | -1.98 a -0.66 | 97 |
| otros_cierre | todas | 467 | 99.33c | 99.36% | +0.02 pts | -0.70 a +0.74 | 3 |
| otros_cierre | tocadas | 450 | 99.32c | 99.33% | +0.02 pts | -0.73 a +0.76 | 3 |
| post_fin_90_97 | todas | 20 | 94.23c | 95.00% | +0.77 pts | -9.14 a +10.68 | 1 |
| post_fin_90_97 | tocadas | 18 | 94.26c | 94.44% | +0.19 pts | -10.81 a +11.19 | 1 |
| TOTAL | todas | 5553 | 98.35c | 97.78% | -0.56 pts | -0.95 a -0.18 | 123 |
| TOTAL | tocadas | 5329 | 98.37c | 97.73% | -0.65 pts | -1.04 a -0.25 | 121 |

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

Aun no hay veredicto: van 4 operaciones cerradas en 4.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
