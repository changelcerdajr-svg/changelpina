# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 7.7 de 28 | corridas: 177
- Capital inicial: $1,000.00 | valor actual: $1,019.06 | P&L: $+19.06 (+1.91%)
- Efectivo libre: $407.56 | en ordenes abiertas: $356.62 (7) | en posiciones: $254.67 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 253 colocadas, 31 llenadas, 82 tocadas sin llenarse (sorteo 30%), 133 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 8 | 98.79c | 100.00% | 67.6-100.0% | +1.21 pts | $+4.97 | 0.21 |
| deportes_previo | 6 | 97.93c | 100.00% | 61.0-100.0% | +2.07 pts | $+6.39 | 0.20 |
| otros_cierre | 11 | 99.04c | 100.00% | 74.1-100.0% | +0.96 pts | $+5.41 | 0.19 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 26 | 98.59c | 100.00% | 87.1-100.0% | +1.41 pts | $+18.85 | 0.23 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.94 | 99.6c | 99.5c | otros_cierre |  | Will UMich Consumer Sentiment be below 44.0 in December? |
| $50.94 | 97.1c | 97.5c | deportes_previo |  | Spread: Al Faisaly Saudi Club (-2.5) |
| $50.94 | 97.9c | 98.0c | deportes_previo |  | Al Taawoun Saudi Club vs. Al Faisaly Saudi Club: O/U 6.5 |
| $50.94 | 99.7c | 99.5c | cripto_cierre |  | Will the price of Bitcoin be less than $38,000 on December 18? |
| $50.90 | 99.7c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,000 on December 18? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2687 | abiertas: 688 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1070 | 98.77c | 99.91% | +1.13 pts | +0.95 a +1.32 | 1 |
| cripto_cierre | tocadas | 793 | 98.64c | 99.87% | +1.23 pts | +0.98 a +1.48 | 1 |
| deportes_previo | todas | 1316 | 98.14c | 98.78% | +0.65 pts | +0.06 a +1.24 | 16 |
| deportes_previo | tocadas | 1117 | 98.06c | 98.66% | +0.60 pts | -0.08 a +1.27 | 15 |
| otros_cierre | todas | 293 | 98.89c | 100.00% | +1.11 pts | +1.04 a +1.18 | 0 |
| otros_cierre | tocadas | 187 | 98.67c | 100.00% | +1.33 pts | +1.24 a +1.41 | 0 |
| post_fin_95_97 | todas | 8 | 95.96c | 100.00% | +4.04 pts | +3.63 a +4.44 | 0 |
| post_fin_95_97 | tocadas | 8 | 95.96c | 100.00% | +4.04 pts | +3.63 a +4.44 | 0 |
| TOTAL | todas | 2687 | 98.47c | 99.37% | +0.90 pts | +0.60 a +1.20 | 17 |
| TOTAL | tocadas | 2105 | 98.33c | 99.24% | +0.91 pts | +0.54 a +1.28 | 16 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)
- 97.9c -> pago 0.0 | deportes_previo | tocada | Spread: Holstein Kiel (-3.5)
- 97.7c -> pago 0.0 | deportes_previo | tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.6c -> pago 0.0 | deportes_previo | tocada | Spread: Bulls (-28.5)

## Veredicto

Aun no hay veredicto: van 26 operaciones cerradas en 7.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
