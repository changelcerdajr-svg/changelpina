# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 5.5 de 28 | corridas: 118
- Capital inicial: $1,000.00 | valor actual: $1,024.90 | P&L: $+24.90 (+2.49%)
- Efectivo libre: $4.85 | en ordenes abiertas: $510.64 (7) | en posiciones: $509.60 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 130 colocadas, 25 llenadas, 28 tocadas sin llenarse (sorteo 30%), 70 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 6 | 99.26c | 100.00% | 61.0-100.0% | +0.74 pts | $+4.54 | 0.04 |
| deportes_previo | 7 | 97.31c | 100.00% | 64.6-100.0% | +2.69 pts | $+19.53 | 0.12 |
| otros_cierre | 5 | 99.80c | 100.00% | 56.6-100.0% | +0.20 pts | $+0.82 | 0.15 |
| post_fin_90_97 | 1 | 96.90c | 100.00% | 20.7-100.0% | +3.10 pts | $+0.20 | 0.08 |
| TOTAL | 19 | 98.58c | 100.00% | 83.2-100.0% | +1.42 pts | $+25.09 | 0.10 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $101.25 | 99.7c | 99.4c | otros_cierre |  | Will the total domestic gross for "Godzilla Minus Zero" be less than $100M by De |
| $100.63 | 97.0c | 97.0c | deportes_previo |  | Spread: Madura United (-1.5) |
| $102.13 | 97.5c | 98.6c | deportes_previo |  | Spread: Gamba Ōsaka (-2.5) |
| $10.31 | 95.8c | 95.8c | deportes_previo |  | Will Inter Kashi FC win on 2026-12-16? |
| $97.33 | 99.8c | 98.9c | otros_cierre |  | Will the US national average gas price be between $3.3900 and $3.3999 on Decembe |
| $97.94 | 99.8c | 99.8c | otros_cierre |  | Will the US national average gas price be $3.4200+ on December 16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6321 | abiertas: 1829 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1588 | 98.84c | 98.80% | -0.04 pts | -0.57 a +0.49 | 19 |
| clima_cierre | tocadas | 1500 | 98.88c | 98.73% | -0.15 pts | -0.71 a +0.41 | 19 |
| cripto_cierre | todas | 960 | 98.69c | 99.58% | +0.89 pts | +0.48 a +1.31 | 4 |
| cripto_cierre | tocadas | 884 | 98.77c | 99.55% | +0.78 pts | +0.33 a +1.23 | 4 |
| deportes_previo | todas | 3115 | 97.92c | 96.73% | -1.19 pts | -1.81 a -0.57 | 102 |
| deportes_previo | tocadas | 3058 | 97.95c | 96.73% | -1.22 pts | -1.84 a -0.59 | 100 |
| otros_cierre | todas | 636 | 99.23c | 99.53% | +0.30 pts | -0.24 a +0.83 | 3 |
| otros_cierre | tocadas | 608 | 99.23c | 99.51% | +0.27 pts | -0.28 a +0.83 | 3 |
| post_fin_90_97 | todas | 22 | 94.21c | 95.45% | +1.25 pts | -7.76 a +10.26 | 1 |
| post_fin_90_97 | tocadas | 20 | 94.23c | 95.00% | +0.77 pts | -9.13 a +10.67 | 1 |
| TOTAL | todas | 6321 | 98.39c | 97.96% | -0.43 pts | -0.77 a -0.08 | 129 |
| TOTAL | tocadas | 6070 | 98.41c | 97.91% | -0.51 pts | -0.86 a -0.15 | 127 |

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

Aun no hay veredicto: van 19 operaciones cerradas en 5.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
