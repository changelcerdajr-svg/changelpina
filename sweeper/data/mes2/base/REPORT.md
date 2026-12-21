# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 10.8 de 28 | corridas: 263
- Capital inicial: $1,000.00 | valor actual: $1,035.46 | P&L: $+35.46 (+3.55%)
- Efectivo libre: $414.49 | en ordenes abiertas: $517.42 (10) | en posiciones: $103.55 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 386 colocadas, 52 llenadas, 153 tocadas sin llenarse (sorteo 30%), 171 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 18 | 98.99c | 100.00% | 82.4-100.0% | +1.01 pts | $+9.33 | 0.22 |
| deportes_previo | 17 | 98.04c | 100.00% | 81.6-100.0% | +1.96 pts | $+17.29 | 0.29 |
| otros_cierre | 14 | 99.06c | 100.00% | 78.5-100.0% | +0.94 pts | $+6.75 | 0.22 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 50 | 98.63c | 100.00% | 92.9-100.0% | +1.37 pts | $+35.46 | 0.26 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.77 | 96.0c | 96.0c | post_fin_95_97 |  | Will the highest temperature in Dallas be between 70°F and 71°F on December 21? |
| $51.77 | 99.7c | 99.7c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 21, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4357 | abiertas: 344 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1549 | 98.77c | 99.87% | +1.10 pts | +0.92 a +1.28 | 2 |
| cripto_cierre | tocadas | 1143 | 98.65c | 99.83% | +1.18 pts | +0.93 a +1.42 | 2 |
| deportes_previo | todas | 2306 | 98.14c | 98.87% | +0.73 pts | +0.30 a +1.16 | 26 |
| deportes_previo | tocadas | 1933 | 98.05c | 98.71% | +0.66 pts | +0.16 a +1.16 | 25 |
| otros_cierre | todas | 478 | 98.86c | 100.00% | +1.14 pts | +1.09 a +1.19 | 0 |
| otros_cierre | tocadas | 322 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| post_fin_95_97 | todas | 24 | 96.27c | 100.00% | +3.73 pts | +3.52 a +3.95 | 0 |
| post_fin_95_97 | tocadas | 20 | 96.20c | 100.00% | +3.80 pts | +3.55 a +4.04 | 0 |
| TOTAL | todas | 4357 | 98.43c | 99.36% | +0.92 pts | +0.69 a +1.16 | 28 |
| TOTAL | tocadas | 3418 | 98.30c | 99.21% | +0.91 pts | +0.62 a +1.21 | 27 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: TOP Oss (-3.5)
- 98.7c -> pago 0.0 | deportes_previo | tocada | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)
- 97.9c -> pago 0.0 | deportes_previo | tocada | Spread: Holstein Kiel (-3.5)

## Veredicto

Aun no hay veredicto: van 50 operaciones cerradas en 10.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
