# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 13.8 de 28 | corridas: 346
- Capital inicial: $1,000.00 | valor actual: $1,069.05 | P&L: $+69.05 (+6.91%)
- Efectivo libre: $269.25 | en ordenes abiertas: $799.80 (15) | en posiciones: $0.00 (0)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 516 colocadas, 90 llenadas, 210 tocadas sin llenarse (sorteo 30%), 201 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 30 | 99.00c | 100.00% | 88.6-100.0% | +1.00 pts | $+15.61 | 0.20 |
| deportes_previo | 32 | 98.07c | 100.00% | 89.3-100.0% | +1.93 pts | $+32.57 | 0.27 |
| otros_cierre | 24 | 98.98c | 100.00% | 86.2-100.0% | +1.02 pts | $+12.81 | 0.29 |
| post_fin_95_97 | 4 | 96.25c | 100.00% | 51.0-100.0% | +3.75 pts | $+8.06 | 0.71 |
| TOTAL | 90 | 98.54c | 100.00% | 95.9-100.0% | +1.46 pts | $+69.05 | 0.27 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5291 | abiertas: 274 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1945 | 98.76c | 99.59% | +0.83 pts | +0.54 a +1.11 | 8 |
| cripto_cierre | tocadas | 1414 | 98.64c | 99.43% | +0.79 pts | +0.40 a +1.19 | 8 |
| deportes_previo | todas | 2690 | 98.09c | 98.53% | +0.44 pts | -0.01 a +0.89 | 41 |
| deportes_previo | tocadas | 2268 | 98.00c | 98.30% | +0.30 pts | -0.22 a +0.83 | 40 |
| otros_cierre | todas | 614 | 98.86c | 99.84% | +0.98 pts | +0.65 a +1.30 | 1 |
| otros_cierre | tocadas | 409 | 98.68c | 99.76% | +1.08 pts | +0.60 a +1.56 | 1 |
| post_fin_95_97 | todas | 42 | 96.18c | 100.00% | +3.82 pts | +3.64 a +4.00 | 0 |
| post_fin_95_97 | tocadas | 33 | 96.21c | 100.00% | +3.79 pts | +3.59 a +3.99 | 0 |
| TOTAL | todas | 5291 | 98.41c | 99.08% | +0.67 pts | +0.42 a +0.92 | 50 |
| TOTAL | tocadas | 4124 | 98.27c | 98.85% | +0.58 pts | +0.25 a +0.90 | 49 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: TOP Oss (-3.5)
- 98.8c -> pago 0.0 | cripto_cierre | tocada | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | deportes_previo | tocada | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.6c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin reach $49,000 on December 22?
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.4c -> pago 0.0 | cripto_cierre | tocada | SpaceX (SPCX) Up or Down - December 21, 12:15PM-12:30PM ET

## Veredicto

Aun no hay veredicto: van 90 operaciones cerradas en 13.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
