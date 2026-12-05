# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 23.7 de 28 | corridas: 572
- Capital inicial: $1,000.00 | valor actual: $1,041.38 | P&L: $+41.38 (+4.14%)
- Efectivo libre: $422.16 | en ordenes abiertas: $364.20 (7) | en posiciones: $259.52 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 916 colocadas, 199 llenadas, 490 tocadas sin llenarse (sorteo 30%), 220 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 58 | 99.02c | 100.00% | 93.8-100.0% | +0.98 pts | $+29.04 | 0.28 |
| deportes_previo | 78 | 98.11c | 98.61% | 93.1-99.8% | +0.50 pts | $+18.75 | 0.33 |
| otros_cierre | 44 | 98.94c | 100.00% | 92.0-100.0% | +1.06 pts | $+23.66 | 0.81 |
| post_fin_95_97 | 14 | 95.96c | 92.56% | 68.5-98.7% | -3.40 pts | $-25.57 | 0.42 |
| TOTAL | 194 | 98.42c | 98.90% | 96.3-99.7% | +0.48 pts | $+45.88 | 0.43 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 89.7c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $52.04 | 98.3c | 99.7c | cripto_cierre |  | Will the price of Bitcoin be less than $50,000 on December 5? |
| $52.05 | 98.2c | 98.0c | cripto_cierre |  | Will the price of Ethereum be above $1,200 on December 5? |
| $52.05 | 99.2c | 99.2c | deportes_previo |  | Spread: MTK Budapest (-3.5) |
| $52.04 | 99.6c | 99.6c | otros_cierre |  | Will the next Claude Opus model (5.6+) be released on December 5, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 9811 | abiertas: 673 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 2721 | 98.71c | 98.97% | +0.26 pts | -0.12 a +0.64 | 28 |
| cripto_cierre | tocadas | 1834 | 98.53c | 98.47% | -0.06 pts | -0.62 a +0.50 | 28 |
| deportes_previo | todas | 5194 | 98.30c | 98.41% | +0.11 pts | -0.22 a +0.44 | 92 |
| deportes_previo | tocadas | 4276 | 98.26c | 98.27% | +0.01 pts | -0.37 a +0.38 | 83 |
| otros_cierre | todas | 1731 | 98.90c | 99.54% | +0.63 pts | +0.31 a +0.96 | 8 |
| otros_cierre | tocadas | 1090 | 98.72c | 99.27% | +0.55 pts | +0.04 a +1.05 | 8 |
| post_fin_95_97 | todas | 165 | 95.87c | 93.33% | -2.54 pts | -6.36 a +1.28 | 11 |
| post_fin_95_97 | tocadas | 143 | 95.90c | 92.31% | -3.59 pts | -7.98 a +0.79 | 11 |
| TOTAL | todas | 9811 | 98.48c | 98.68% | +0.20 pts | -0.02 a +0.42 | 139 |
| TOTAL | tocadas | 7343 | 98.35c | 98.35% | -0.00 pts | -0.28 a +0.28 | 130 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 8.5
- 99.4c -> pago 0.0 | otros_cierre | tocada | Will Paul Cézanne's “Arlequin” sell for between $110m and $120m at auction?
- 99.4c -> pago 0.0 | deportes_previo | tocada | Spread: Preston North End FC (-3.5)
- 99.3c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin dip to $52,000 on December 3?
- 99.2c -> pago 0.0 | deportes_previo | tocada | FC UTA Arad vs. Universitatea Craiova CS: O/U 7.5
- 99.1c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin dip to $69,000 on November 12?
- 99.1c -> pago 0.0 | otros_cierre | tocada | Will Microsoft (MSFT) close above $500 on November 19?
- 99.0c -> pago 0.0 | deportes_previo | tocada | SC Paderborn 07 vs. FC Schalke 04: O/U 7.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | CD Atlético Paso vs. Sevilla FC: O/U 8.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | Anthropic vs OpenAI - greater valuation growth November 2026

## Veredicto

Aun no hay veredicto: van 194 operaciones cerradas en 23.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
