# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 15.3 de 28 | corridas: 386
- Capital inicial: $1,000.00 | valor actual: $1,081.25 | P&L: $+81.25 (+8.12%)
- Efectivo libre: $433.63 | en ordenes abiertas: $593.75 (11) | en posiciones: $53.87 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 582 colocadas, 104 llenadas, 247 tocadas sin llenarse (sorteo 30%), 220 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 34 | 98.95c | 100.00% | 89.8-100.0% | +1.05 pts | $+18.84 | 0.18 |
| deportes_previo | 37 | 98.10c | 100.00% | 90.6-100.0% | +1.90 pts | $+37.18 | 0.29 |
| otros_cierre | 26 | 99.03c | 100.00% | 87.1-100.0% | +0.97 pts | $+13.13 | 0.30 |
| post_fin_95_97 | 6 | 96.29c | 100.00% | 61.0-100.0% | +3.71 pts | $+12.10 | 0.64 |
| TOTAL | 103 | 98.51c | 100.00% | 96.4-100.0% | +1.49 pts | $+81.25 | 0.28 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $53.87 | 98.7c | 98.7c | cripto_cierre |  | Will the next GPT Sol model (6.3+) be released on December 25, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5748 | abiertas: 293 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2152 | 98.75c | 99.63% | +0.88 pts | +0.63 a +1.14 | 8 |
| cripto_cierre | tocadas | 1552 | 98.62c | 99.48% | +0.86 pts | +0.50 a +1.22 | 8 |
| deportes_previo | todas | 2779 | 98.11c | 98.51% | +0.40 pts | -0.05 a +0.84 | 43 |
| deportes_previo | tocadas | 2316 | 98.00c | 98.34% | +0.34 pts | -0.18 a +0.85 | 40 |
| otros_cierre | todas | 766 | 98.89c | 99.87% | +0.98 pts | +0.73 a +1.24 | 1 |
| otros_cierre | tocadas | 522 | 98.71c | 99.81% | +1.09 pts | +0.72 a +1.47 | 1 |
| post_fin_95_97 | todas | 51 | 96.20c | 100.00% | +3.80 pts | +3.63 a +3.97 | 0 |
| post_fin_95_97 | tocadas | 41 | 96.21c | 100.00% | +3.79 pts | +3.60 a +3.97 | 0 |
| TOTAL | todas | 5748 | 98.43c | 99.12% | +0.69 pts | +0.45 a +0.93 | 52 |
| TOTAL | tocadas | 4431 | 98.29c | 98.93% | +0.64 pts | +0.34 a +0.94 | 49 |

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

Aun no hay veredicto: van 103 operaciones cerradas en 15.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
