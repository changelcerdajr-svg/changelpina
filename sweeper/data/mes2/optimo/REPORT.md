# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 4.8 de 28 | corridas: 102
- Capital inicial: $1,000.00 | valor actual: $1,001.14 | P&L: $+1.14 (+0.11%)
- Efectivo libre: $200.94 | en ordenes abiertas: $550.12 (11) | en posiciones: $250.12 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 164 colocadas, 7 llenadas, 12 tocadas sin llenarse (sorteo 30%), 134 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 1 | 99.50c | 100.00% | 20.7-100.0% | +0.50 pts | $+0.25 | 0.04 |
| otros_cierre | 1 | 98.20c | 100.00% | 20.7-100.0% | +1.80 pts | $+0.92 | 0.04 |
| TOTAL | 2 | 98.85c | 100.00% | 34.2-100.0% | +1.15 pts | $+1.17 | 0.04 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.00 | 98.4c | 98.0c | otros_cierre |  | Will Apple (AAPL) close above $340 on December 15? |
| $50.00 | 99.4c | 99.4c | otros_cierre |  | Will Microsoft (MSFT) close above $450 on December 15? |
| $50.06 | 98.9c | 98.9c | otros_cierre |  | Will Google (GOOGL) close above $280 on December 15? |
| $50.06 | 98.9c | 98.9c | cripto_cierre |  | EWY (EWY) Up or Down on December 15? |
| $50.00 | 98.3c | 98.7c | deportes_ganador |  | Youngstown State Penguins vs. Ole Miss Rebels |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1854 | abiertas: 433 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 790 | 98.90c | 99.24% | +0.34 pts | -0.26 a +0.95 | 6 |
| clima_cierre | tocadas | 414 | 98.63c | 98.55% | -0.08 pts | -1.23 a +1.07 | 6 |
| cripto_cierre | todas | 780 | 98.86c | 100.00% | +1.14 pts | +1.08 a +1.19 | 0 |
| cripto_cierre | tocadas | 612 | 98.76c | 100.00% | +1.24 pts | +1.18 a +1.31 | 0 |
| deportes_ganador | todas | 94 | 98.52c | 100.00% | +1.48 pts | +1.33 a +1.64 | 0 |
| deportes_ganador | tocadas | 57 | 98.30c | 100.00% | +1.70 pts | +1.50 a +1.90 | 0 |
| otros_cierre | todas | 190 | 98.89c | 100.00% | +1.11 pts | +1.03 a +1.19 | 0 |
| otros_cierre | tocadas | 121 | 98.69c | 100.00% | +1.31 pts | +1.22 a +1.40 | 0 |
| TOTAL | todas | 1854 | 98.86c | 99.68% | +0.81 pts | +0.55 a +1.07 | 6 |
| TOTAL | tocadas | 1204 | 98.69c | 99.50% | +0.82 pts | +0.42 a +1.21 | 6 |

Peores casos del registro sombra:

- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?

## Veredicto

Aun no hay veredicto: van 2 operaciones cerradas en 4.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
