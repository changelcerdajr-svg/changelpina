# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 4.9 de 28 | corridas: 105
- Capital inicial: $1,000.00 | valor actual: $1,003.60 | P&L: $+3.60 (+0.36%)
- Efectivo libre: $202.52 | en ordenes abiertas: $650.83 (13) | en posiciones: $150.05 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 171 colocadas, 9 llenadas, 15 tocadas sin llenarse (sorteo 30%), 134 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 2 | 99.20c | 100.00% | 34.2-100.0% | +0.80 pts | $+0.81 | 0.08 |
| otros_cierre | 4 | 98.73c | 100.00% | 51.0-100.0% | +1.27 pts | $+2.59 | 0.14 |
| TOTAL | 6 | 98.88c | 100.00% | 61.0-100.0% | +1.12 pts | $+3.40 | 0.12 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.00 | 98.3c | 98.7c | deportes_ganador |  | Youngstown State Penguins vs. Ole Miss Rebels |
| $50.00 | 99.3c | 99.3c | deportes_ganador |  | Campbell Fighting Camels vs. Duke Blue Devils |
| $50.05 | 99.8c | 99.8c | deportes_ganador |  | Will "Tyson Fury vs. Anthony Joshua" be the top global Netflix show this week? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1880 | abiertas: 462 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 807 | 98.90c | 99.26% | +0.36 pts | -0.23 a +0.95 | 6 |
| clima_cierre | tocadas | 424 | 98.64c | 98.58% | -0.05 pts | -1.17 a +1.07 | 6 |
| cripto_cierre | todas | 780 | 98.86c | 100.00% | +1.14 pts | +1.08 a +1.19 | 0 |
| cripto_cierre | tocadas | 612 | 98.76c | 100.00% | +1.24 pts | +1.18 a +1.31 | 0 |
| deportes_ganador | todas | 96 | 98.52c | 100.00% | +1.48 pts | +1.33 a +1.64 | 0 |
| deportes_ganador | tocadas | 58 | 98.29c | 100.00% | +1.71 pts | +1.51 a +1.90 | 0 |
| otros_cierre | todas | 197 | 98.85c | 100.00% | +1.15 pts | +1.06 a +1.23 | 0 |
| otros_cierre | tocadas | 127 | 98.65c | 100.00% | +1.35 pts | +1.25 a +1.44 | 0 |
| TOTAL | todas | 1880 | 98.86c | 99.68% | +0.82 pts | +0.57 a +1.08 | 6 |
| TOTAL | tocadas | 1221 | 98.68c | 99.51% | +0.83 pts | +0.43 a +1.22 | 6 |

Peores casos del registro sombra:

- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?

## Veredicto

Aun no hay veredicto: van 6 operaciones cerradas en 4.9 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
