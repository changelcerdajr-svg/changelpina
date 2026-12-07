# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-11T22:05:26Z | dias corridos: 26.0 de 28 | corridas: 632
- Capital inicial: $1,000.00 | valor actual: $1,054.01 | P&L: $+54.01 (+5.40%)
- Efectivo libre: $428.13 | en ordenes abiertas: $421.32 (8) | en posiciones: $208.73 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 993 colocadas, 213 llenadas, 526 tocadas sin llenarse (sorteo 30%), 246 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 65 | 99.00c | 100.00% | 94.4-100.0% | +1.00 pts | $+33.33 | 0.28 |
| deportes_previo | 84 | 98.13c | 98.72% | 93.6-99.8% | +0.59 pts | $+24.04 | 0.34 |
| otros_cierre | 45 | 98.96c | 100.00% | 92.1-100.0% | +1.04 pts | $+23.86 | 0.81 |
| post_fin_95_97 | 15 | 95.92c | 93.06% | 70.2-98.8% | -2.86 pts | $-23.06 | 0.39 |
| TOTAL | 209 | 98.42c | 98.98% | 96.6-99.7% | +0.56 pts | $+58.18 | 0.43 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-53.71 | 95.9c | 0.0 | post_fin_95_97 | San Diego State vs. Boise State |
| $-52.40 | 97.0c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.32 | 99.5c | 89.7c | deportes_previo |  | Spread: FK Livyi Bereh (-2.5) |
| $52.15 | 99.3c | 99.3c | otros_cierre |  | Will "Violent Night 2" Opening Weekend Box Office be between 10m and 12m? |
| $52.63 | 98.3c | 100.0c | cripto_cierre |  | Meta (META) Up or Down on December 7? |
| $52.63 | 98.4c | 98.4c | otros_cierre |  | Will Apple (AAPL) close above $360 on December 7? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 11031 | abiertas: 407 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 3021 | 98.71c | 99.04% | +0.33 pts | -0.01 a +0.68 | 29 |
| cripto_cierre | tocadas | 2070 | 98.53c | 98.60% | +0.07 pts | -0.44 a +0.57 | 29 |
| deportes_previo | todas | 6070 | 98.31c | 98.49% | +0.18 pts | -0.12 a +0.48 | 101 |
| deportes_previo | tocadas | 4979 | 98.27c | 98.35% | +0.09 pts | -0.26 a +0.43 | 91 |
| otros_cierre | todas | 1756 | 98.91c | 99.54% | +0.64 pts | +0.32 a +0.96 | 8 |
| otros_cierre | tocadas | 1106 | 98.72c | 99.28% | +0.55 pts | +0.05 a +1.05 | 8 |
| post_fin_95_97 | todas | 184 | 95.88c | 94.02% | -1.85 pts | -5.29 a +1.58 | 11 |
| post_fin_95_97 | tocadas | 157 | 95.91c | 92.99% | -2.92 pts | -6.92 a +1.09 | 11 |
| TOTAL | todas | 11031 | 98.47c | 98.74% | +0.26 pts | +0.06 a +0.47 | 149 |
| TOTAL | tocadas | 8312 | 98.35c | 98.44% | +0.09 pts | -0.17 a +0.35 | 139 |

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

Aun no hay veredicto: van 209 operaciones cerradas en 26.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
