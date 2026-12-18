# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 7.8 de 28 | corridas: 182
- Capital inicial: $1,000.00 | valor actual: $1,021.98 | P&L: $+21.98 (+2.20%)
- Efectivo libre: $409.52 | en ordenes abiertas: $561.47 (11) | en posiciones: $50.98 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 264 colocadas, 32 llenadas, 87 tocadas sin llenarse (sorteo 30%), 134 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 10 | 98.97c | 100.00% | 72.2-100.0% | +1.03 pts | $+5.27 | 0.23 |
| deportes_previo | 8 | 97.82c | 100.00% | 67.6-100.0% | +2.18 pts | $+9.00 | 0.26 |
| otros_cierre | 12 | 99.08c | 100.00% | 75.7-100.0% | +0.92 pts | $+5.61 | 0.21 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 31 | 98.62c | 100.00% | 89.0-100.0% | +1.38 pts | $+21.98 | 0.25 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.98 | 98.9c | 98.9c | otros_cierre |  | Will NVIDIA (NVDA) hit (HIGH) $152 Week of December 14 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2789 | abiertas: 684 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1128 | 98.78c | 99.91% | +1.13 pts | +0.95 a +1.31 | 1 |
| cripto_cierre | tocadas | 846 | 98.66c | 99.88% | +1.22 pts | +0.98 a +1.46 | 1 |
| deportes_previo | todas | 1352 | 98.13c | 98.74% | +0.61 pts | +0.02 a +1.20 | 17 |
| deportes_previo | tocadas | 1147 | 98.06c | 98.61% | +0.55 pts | -0.13 a +1.23 | 16 |
| otros_cierre | todas | 301 | 98.90c | 100.00% | +1.10 pts | +1.03 a +1.17 | 0 |
| otros_cierre | tocadas | 191 | 98.69c | 100.00% | +1.31 pts | +1.23 a +1.40 | 0 |
| post_fin_95_97 | todas | 8 | 95.96c | 100.00% | +4.04 pts | +3.63 a +4.44 | 0 |
| post_fin_95_97 | tocadas | 8 | 95.96c | 100.00% | +4.04 pts | +3.63 a +4.44 | 0 |
| TOTAL | todas | 2789 | 98.47c | 99.35% | +0.88 pts | +0.59 a +1.18 | 18 |
| TOTAL | tocadas | 2192 | 98.34c | 99.22% | +0.89 pts | +0.52 a +1.25 | 17 |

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

Aun no hay veredicto: van 31 operaciones cerradas en 7.8 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
