# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 11.0 de 28 | corridas: 268
- Capital inicial: $1,000.00 | valor actual: $1,037.35 | P&L: $+37.35 (+3.74%)
- Efectivo libre: $364.99 | en ordenes abiertas: $465.06 (9) | en posiciones: $205.41 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 390 colocadas, 54 llenadas, 155 tocadas sin llenarse (sorteo 30%), 172 expiradas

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
| $51.77 | 96.0c | 99.6c | post_fin_95_97 |  | Will the highest temperature in Dallas be between 70°F and 71°F on December 21? |
| $50.78 | 97.2c | 97.2c | deportes_previo |  | Spread: Pacers (-16.5) |
| $51.77 | 99.7c | 99.6c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 21, 2026? |
| $51.09 | 99.8c | 99.9c | cripto_cierre |  | Will Bitcoin reach $51,000 on December 21? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4419 | abiertas: 309 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1555 | 98.77c | 99.87% | +1.10 pts | +0.92 a +1.28 | 2 |
| cripto_cierre | tocadas | 1148 | 98.65c | 99.83% | +1.18 pts | +0.93 a +1.42 | 2 |
| deportes_previo | todas | 2345 | 98.14c | 98.85% | +0.70 pts | +0.27 a +1.14 | 27 |
| deportes_previo | tocadas | 1968 | 98.05c | 98.68% | +0.63 pts | +0.12 a +1.13 | 26 |
| otros_cierre | todas | 495 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.18 | 0 |
| otros_cierre | tocadas | 329 | 98.69c | 100.00% | +1.31 pts | +1.25 a +1.37 | 0 |
| post_fin_95_97 | todas | 24 | 96.27c | 100.00% | +3.73 pts | +3.52 a +3.95 | 0 |
| post_fin_95_97 | tocadas | 20 | 96.20c | 100.00% | +3.80 pts | +3.55 a +4.04 | 0 |
| TOTAL | todas | 4419 | 98.44c | 99.34% | +0.91 pts | +0.67 a +1.15 | 29 |
| TOTAL | tocadas | 3465 | 98.30c | 99.19% | +0.89 pts | +0.60 a +1.19 | 28 |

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
- 98.0c -> pago 0.0 | deportes_previo | tocada | Manisa Futbol Kulubu vs. Sariyer SK: O/U 6.5

## Veredicto

Aun no hay veredicto: van 50 operaciones cerradas en 11.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
