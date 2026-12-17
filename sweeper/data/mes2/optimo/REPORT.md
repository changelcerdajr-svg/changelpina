# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 6.1 de 28 | corridas: 134
- Capital inicial: $1,000.00 | valor actual: $1,010.46 | P&L: $+10.46 (+1.05%)
- Efectivo libre: $205.13 | en ordenes abiertas: $555.25 (11) | en posiciones: $252.61 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 221 colocadas, 23 llenadas, 37 tocadas sin llenarse (sorteo 30%), 150 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 1 | 97.50c | 100.00% | 20.7-100.0% | +2.50 pts | $+1.29 | 0.92 |
| cripto_cierre | 5 | 98.92c | 100.00% | 56.6-100.0% | +1.08 pts | $+2.76 | 0.28 |
| deportes_ganador | 7 | 98.27c | 100.00% | 64.6-100.0% | +1.73 pts | $+6.15 | 0.45 |
| otros_cierre | 5 | 98.90c | 100.00% | 56.6-100.0% | +1.10 pts | $+2.79 | 0.15 |
| TOTAL | 18 | 98.58c | 100.00% | 82.4-100.0% | +1.42 pts | $+12.99 | 0.34 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 98.2c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.61 | 99.4c | 99.4c | cripto_cierre |  | Will Ethereum reach $1,500 on December 16? |
| $50.61 | 99.0c | 97.5c | cripto_cierre |  | Will Ethereum reach $1,450 on December 16? |
| $50.60 | 97.4c | 95.6c | deportes_ganador |  | Dota 2: Indonesia vs Venezuela (BO1) - IESF World Championship Group A |
| $50.60 | 97.5c | 97.4c | deportes_ganador |  | Will Abha Saudi Club win on 2026-12-17? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2329 | abiertas: 479 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 1034 | 98.93c | 99.32% | +0.39 pts | -0.10 a +0.89 | 7 |
| clima_cierre | tocadas | 535 | 98.66c | 98.69% | +0.04 pts | -0.92 a +1.00 | 7 |
| cripto_cierre | todas | 913 | 98.84c | 100.00% | +1.16 pts | +1.11 a +1.21 | 0 |
| cripto_cierre | tocadas | 689 | 98.73c | 100.00% | +1.27 pts | +1.21 a +1.33 | 0 |
| deportes_ganador | todas | 130 | 98.48c | 99.23% | +0.76 pts | -0.74 a +2.25 | 1 |
| deportes_ganador | tocadas | 86 | 98.29c | 100.00% | +1.71 pts | +1.55 a +1.88 | 0 |
| otros_cierre | todas | 252 | 98.93c | 100.00% | +1.07 pts | +1.00 a +1.15 | 0 |
| otros_cierre | tocadas | 154 | 98.70c | 100.00% | +1.30 pts | +1.21 a +1.39 | 0 |
| TOTAL | todas | 2329 | 98.87c | 99.66% | +0.79 pts | +0.55 a +1.03 | 8 |
| TOTAL | tocadas | 1464 | 98.67c | 99.52% | +0.85 pts | +0.49 a +1.20 | 7 |

Peores casos del registro sombra:

- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.4c -> pago 0.0 | deportes_ganador | no tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Munich be 9°C or higher on December 16?

## Veredicto

Aun no hay veredicto: van 18 operaciones cerradas en 6.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
