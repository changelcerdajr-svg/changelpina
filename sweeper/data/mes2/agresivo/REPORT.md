# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 5.7 de 28 | corridas: 124
- Capital inicial: $1,000.00 | valor actual: $1,032.10 | P&L: $+32.10 (+3.21%)
- Efectivo libre: $4.27 | en ordenes abiertas: $511.16 (5) | en posiciones: $517.39 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 145 colocadas, 30 llenadas, 35 tocadas sin llenarse (sorteo 30%), 75 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 6 | 99.26c | 100.00% | 61.0-100.0% | +0.74 pts | $+4.54 | 0.04 |
| deportes_previo | 11 | 97.39c | 100.00% | 74.1-100.0% | +2.61 pts | $+27.27 | 0.14 |
| otros_cierre | 5 | 99.80c | 100.00% | 56.6-100.0% | +0.20 pts | $+0.82 | 0.15 |
| post_fin_90_97 | 1 | 96.90c | 100.00% | 20.7-100.0% | +3.10 pts | $+0.20 | 0.08 |
| TOTAL | 23 | 98.43c | 100.00% | 85.7-100.0% | +1.57 pts | $+32.82 | 0.12 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $99.85 | 97.7c | 98.0c | deportes_previo |  | Spread: Al Shabab Saudi Club (-3.5) |
| $97.33 | 99.8c | 98.9c | otros_cierre |  | Will the US national average gas price be between $3.3900 and $3.3999 on Decembe |
| $97.94 | 99.8c | 99.8c | otros_cierre |  | Will the US national average gas price be $3.4200+ on December 16? |
| $7.78 | 99.8c | 100.0c | otros_cierre |  | Will the US national average gas price be less than $3.3800 on December 16? |
| $10.28 | 97.4c | 97.8c | deportes_previo |  | Spread: Al Fayha Saudi Club (-1.5) |
| $102.96 | 99.7c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,200 on December 16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6574 | abiertas: 2196 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1690 | 98.86c | 98.88% | +0.02 pts | -0.48 a +0.52 | 19 |
| clima_cierre | tocadas | 1601 | 98.90c | 98.81% | -0.08 pts | -0.61 a +0.44 | 19 |
| cripto_cierre | todas | 1009 | 98.71c | 99.60% | +0.89 pts | +0.50 a +1.29 | 4 |
| cripto_cierre | tocadas | 928 | 98.78c | 99.57% | +0.79 pts | +0.36 a +1.21 | 4 |
| deportes_previo | todas | 3203 | 97.93c | 96.78% | -1.15 pts | -1.75 a -0.54 | 103 |
| deportes_previo | tocadas | 3144 | 97.96c | 96.79% | -1.17 pts | -1.78 a -0.56 | 101 |
| otros_cierre | todas | 649 | 99.23c | 99.54% | +0.30 pts | -0.22 a +0.82 | 3 |
| otros_cierre | tocadas | 621 | 99.23c | 99.52% | +0.28 pts | -0.26 a +0.83 | 3 |
| post_fin_90_97 | todas | 23 | 94.20c | 95.65% | +1.45 pts | -7.17 a +10.07 | 1 |
| post_fin_90_97 | tocadas | 21 | 94.22c | 95.24% | +1.02 pts | -8.42 a +10.45 | 1 |
| TOTAL | todas | 6574 | 98.40c | 98.02% | -0.38 pts | -0.71 a -0.05 | 130 |
| TOTAL | tocadas | 6315 | 98.43c | 97.97% | -0.46 pts | -0.80 a -0.11 | 128 |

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

Aun no hay veredicto: van 23 operaciones cerradas en 5.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
