# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 5.2 de 28 | corridas: 113
- Capital inicial: $1,000.00 | valor actual: $1,001.25 | P&L: $+1.25 (+0.12%)
- Efectivo libre: $203.16 | en ordenes abiertas: $550.86 (11) | en posiciones: $251.00 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 184 colocadas, 15 llenadas, 19 tocadas sin llenarse (sorteo 30%), 139 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 3 | 99.27c | 100.00% | 43.8-100.0% | +0.73 pts | $+1.11 | 0.15 |
| deportes_ganador | 3 | 99.13c | 100.00% | 43.8-100.0% | +0.87 pts | $+1.32 | 0.26 |
| otros_cierre | 4 | 98.73c | 100.00% | 51.0-100.0% | +1.27 pts | $+2.59 | 0.14 |
| TOTAL | 10 | 99.01c | 100.00% | 72.2-100.0% | +0.99 pts | $+5.02 | 0.18 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 98.2c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.22 | 97.5c | 92.0c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 16? |
| $50.19 | 97.1c | 97.1c | cripto_cierre |  | Will the price of Bitcoin be less than $42,000 on December 16? |
| $50.22 | 97.2c | 97.0c | deportes_ganador |  | North Florida Ospreys vs. Texas Tech Red Raiders (W) |
| $50.18 | 97.7c | 97.5c | deportes_ganador |  | Will SBV Vitesse win on 2026-12-16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2052 | abiertas: 403 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 882 | 98.90c | 99.32% | +0.42 pts | -0.12 a +0.96 | 6 |
| clima_cierre | tocadas | 465 | 98.64c | 98.71% | +0.07 pts | -0.96 a +1.09 | 6 |
| cripto_cierre | todas | 829 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.19 | 0 |
| cripto_cierre | tocadas | 638 | 98.76c | 100.00% | +1.24 pts | +1.18 a +1.30 | 0 |
| deportes_ganador | todas | 118 | 98.51c | 99.15% | +0.64 pts | -1.01 a +2.29 | 1 |
| deportes_ganador | tocadas | 77 | 98.36c | 100.00% | +1.64 pts | +1.48 a +1.81 | 0 |
| otros_cierre | todas | 223 | 98.87c | 100.00% | +1.13 pts | +1.05 a +1.20 | 0 |
| otros_cierre | tocadas | 147 | 98.69c | 100.00% | +1.31 pts | +1.23 a +1.40 | 0 |
| TOTAL | todas | 2052 | 98.86c | 99.66% | +0.80 pts | +0.54 a +1.05 | 7 |
| TOTAL | tocadas | 1327 | 98.69c | 99.55% | +0.86 pts | +0.50 a +1.22 | 6 |

Peores casos del registro sombra:

- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.4c -> pago 0.0 | deportes_ganador | no tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?

## Veredicto

Aun no hay veredicto: van 10 operaciones cerradas en 5.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
