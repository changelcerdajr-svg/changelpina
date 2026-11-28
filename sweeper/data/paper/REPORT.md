# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 16.8 de 28 | corridas: 393
- Capital inicial: $1,000.00 | valor actual: $1,001.71 | P&L: $+1.71 (+0.17%)
- Efectivo libre: $402.55 | en ordenes abiertas: $344.17 (7) | en posiciones: $258.26 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $51.82 en 1 posiciones
- Ordenes virtuales: 669 colocadas, 147 llenadas, 367 tocadas sin llenarse (sorteo 30%), 148 expiradas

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
| $50.12 | 98.7c | 98.5c | deportes_previo |  | Prairie View A&M Panthers vs. Iowa Hawkeyes |
| $50.20 | 99.8c | 99.8c | cripto_cierre |  | Will the price of Bitcoin be less than $52,000 on November 28? |
| $50.26 | 99.4c | 95.5c | deportes_previo |  | Spread: Yellow-Red KV Mechelen (-3.5) |
| $5.60 | 97.3c | 97.0c | deportes_previo |  | Cercle Brugge vs. Yellow-Red KV Mechelen: O/U 6.5 |
| $50.26 | 99.0c | 97.0c | deportes_previo |  | Spread: LKP Motor Lublin (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6225 | abiertas: 610 | abiertas mas de 7 dias despues de su fecha de fin: 5

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1745 | 98.71c | 99.37% | +0.66 pts | +0.29 a +1.03 | 11 |
| cripto_cierre | tocadas | 1216 | 98.54c | 99.10% | +0.56 pts | +0.03 a +1.09 | 11 |
| deportes_previo | todas | 3533 | 98.30c | 98.60% | +0.30 pts | -0.08 a +0.68 | 51 |
| deportes_previo | tocadas | 2905 | 98.27c | 98.54% | +0.27 pts | -0.16 a +0.70 | 44 |
| otros_cierre | todas | 837 | 98.86c | 99.40% | +0.54 pts | +0.02 a +1.07 | 5 |
| otros_cierre | tocadas | 542 | 98.69c | 99.08% | +0.38 pts | -0.43 a +1.19 | 5 |
| post_fin_95_97 | todas | 110 | 95.91c | 91.82% | -4.09 pts | -9.24 a +1.06 | 9 |
| post_fin_95_97 | tocadas | 98 | 95.92c | 90.82% | -5.11 pts | -10.85 a +0.64 | 9 |
| TOTAL | todas | 6225 | 98.45c | 98.80% | +0.36 pts | +0.09 a +0.62 | 76 |
| TOTAL | tocadas | 4761 | 98.34c | 98.58% | +0.25 pts | -0.09 a +0.58 | 69 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 8.5
- 99.4c -> pago 0.0 | otros_cierre | tocada | Will Paul Cézanne's “Arlequin” sell for between $110m and $120m at auction?
- 99.4c -> pago 0.0 | deportes_previo | tocada | Spread: Preston North End FC (-3.5)
- 99.2c -> pago 0.0 | deportes_previo | tocada | FC UTA Arad vs. Universitatea Craiova CS: O/U 7.5
- 99.1c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin dip to $69,000 on November 12?
- 99.1c -> pago 0.0 | otros_cierre | tocada | Will Microsoft (MSFT) close above $500 on November 19?
- 99.0c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 7.5
- 98.9c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $275 on November 19?
- 98.9c -> pago 0.0 | deportes_previo | tocada | Dundee FC vs. Heart of Midlothian FC: O/U 7.5
- 98.8c -> pago 0.0 | deportes_previo | no tocada | Milton Keynes Dons FC vs. Burton Albion FC: O/U 7.5

## Veredicto

Aun no hay veredicto: van 141 operaciones cerradas en 16.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
