# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 16.7 de 28 | corridas: 390
- Capital inicial: $1,000.00 | valor actual: $1,005.20 | P&L: $+5.20 (+0.52%)
- Efectivo libre: $402.11 | en ordenes abiertas: $350.21 (8) | en posiciones: $252.66 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $51.82 en 1 posiciones
- Ordenes virtuales: 668 colocadas, 146 llenadas, 367 tocadas sin llenarse (sorteo 30%), 147 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 42 | 98.98c | 100.00% | 91.6-100.0% | +1.02 pts | $+21.81 | 0.28 |
| deportes_previo | 55 | 98.11c | 98.08% | 90.4-99.7% | -0.03 pts | $-1.20 | 0.32 |
| otros_cierre | 34 | 98.96c | 100.00% | 89.8-100.0% | +1.04 pts | $+18.44 | 0.38 |
| post_fin_95_97 | 10 | 95.96c | 89.69% | 59.6-98.2% | -6.27 pts | $-34.07 | 0.39 |
| TOTAL | 141 | 98.42c | 98.51% | 95.0-99.6% | +0.09 pts | $+4.98 | 0.33 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.82 | 98.5c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $50.12 | 98.7c | 99.4c | deportes_previo |  | Prairie View A&M Panthers vs. Iowa Hawkeyes |
| $50.20 | 99.8c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be less than $52,000 on November 28? |
| $50.26 | 99.4c | 99.4c | deportes_previo |  | Spread: Yellow-Red KV Mechelen (-3.5) |
| $50.26 | 99.0c | 99.0c | deportes_previo |  | Spread: LKP Motor Lublin (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6173 | abiertas: 608 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1745 | 98.71c | 99.37% | +0.66 pts | +0.29 a +1.03 | 11 |
| cripto_cierre | tocadas | 1216 | 98.54c | 99.10% | +0.56 pts | +0.03 a +1.09 | 11 |
| deportes_previo | todas | 3481 | 98.30c | 98.75% | +0.45 pts | +0.09 a +0.82 | 45 |
| deportes_previo | tocadas | 2854 | 98.27c | 98.69% | +0.42 pts | +0.01 a +0.83 | 39 |
| otros_cierre | todas | 837 | 98.86c | 99.40% | +0.54 pts | +0.02 a +1.07 | 5 |
| otros_cierre | tocadas | 542 | 98.69c | 99.08% | +0.38 pts | -0.43 a +1.19 | 5 |
| post_fin_95_97 | todas | 110 | 95.91c | 91.82% | -4.09 pts | -9.24 a +1.06 | 9 |
| post_fin_95_97 | tocadas | 98 | 95.92c | 90.82% | -5.11 pts | -10.85 a +0.64 | 9 |
| TOTAL | todas | 6173 | 98.45c | 98.89% | +0.44 pts | +0.18 a +0.70 | 70 |
| TOTAL | tocadas | 4710 | 98.34c | 98.67% | +0.34 pts | +0.01 a +0.66 | 64 |

Peores casos del registro sombra:

- 99.4c -> pago 0.0 | otros_cierre | tocada | Will Paul Cézanne's “Arlequin” sell for between $110m and $120m at auction?
- 99.4c -> pago 0.0 | deportes_previo | tocada | Spread: Preston North End FC (-3.5)
- 99.2c -> pago 0.0 | deportes_previo | tocada | FC UTA Arad vs. Universitatea Craiova CS: O/U 7.5
- 99.1c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin dip to $69,000 on November 12?
- 99.1c -> pago 0.0 | otros_cierre | tocada | Will Microsoft (MSFT) close above $500 on November 19?
- 98.9c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $275 on November 19?
- 98.9c -> pago 0.0 | deportes_previo | tocada | Dundee FC vs. Heart of Midlothian FC: O/U 7.5
- 98.8c -> pago 0.0 | deportes_previo | no tocada | Milton Keynes Dons FC vs. Burton Albion FC: O/U 7.5
- 98.8c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin dip to $57,000 on November 20?
- 98.8c -> pago 0.0 | deportes_previo | tocada | Spread: Charlton Athletic FC (-3.5)

## Veredicto

Aun no hay veredicto: van 141 operaciones cerradas en 16.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
