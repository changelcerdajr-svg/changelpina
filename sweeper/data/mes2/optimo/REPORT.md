# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 4.7 de 28 | corridas: 100
- Capital inicial: $1,000.00 | valor actual: $1,001.17 | P&L: $+1.17 (+0.12%)
- Efectivo libre: $200.93 | en ordenes abiertas: $650.23 (13) | en posiciones: $150.00 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 162 colocadas, 5 llenadas, 10 tocadas sin llenarse (sorteo 30%), 134 expiradas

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
| $50.00 | 98.4c | 98.4c | otros_cierre |  | Will Apple (AAPL) close above $340 on December 15? |
| $50.00 | 99.4c | 99.4c | otros_cierre |  | Will Microsoft (MSFT) close above $450 on December 15? |
| $50.00 | 98.3c | 98.3c | deportes_ganador |  | Youngstown State Penguins vs. Ole Miss Rebels |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1787 | abiertas: 462 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 787 | 98.90c | 99.24% | +0.34 pts | -0.26 a +0.95 | 6 |
| clima_cierre | tocadas | 412 | 98.63c | 98.54% | -0.09 pts | -1.24 a +1.07 | 6 |
| cripto_cierre | todas | 720 | 98.84c | 100.00% | +1.16 pts | +1.10 a +1.22 | 0 |
| cripto_cierre | tocadas | 564 | 98.73c | 100.00% | +1.27 pts | +1.21 a +1.33 | 0 |
| deportes_ganador | todas | 94 | 98.52c | 100.00% | +1.48 pts | +1.33 a +1.64 | 0 |
| deportes_ganador | tocadas | 57 | 98.30c | 100.00% | +1.70 pts | +1.50 a +1.90 | 0 |
| otros_cierre | todas | 186 | 98.89c | 100.00% | +1.11 pts | +1.03 a +1.19 | 0 |
| otros_cierre | tocadas | 118 | 98.69c | 100.00% | +1.31 pts | +1.21 a +1.40 | 0 |
| TOTAL | todas | 1787 | 98.85c | 99.66% | +0.81 pts | +0.54 a +1.08 | 6 |
| TOTAL | tocadas | 1151 | 98.67c | 99.48% | +0.81 pts | +0.39 a +1.23 | 6 |

Peores casos del registro sombra:

- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?

## Veredicto

Aun no hay veredicto: van 2 operaciones cerradas en 4.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
