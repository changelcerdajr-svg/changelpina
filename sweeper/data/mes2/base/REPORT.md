# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 9.1 de 28 | corridas: 217
- Capital inicial: $1,000.00 | valor actual: $1,026.79 | P&L: $+26.79 (+2.68%)
- Efectivo libre: $411.45 | en ordenes abiertas: $511.45 (10) | en posiciones: $102.54 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 311 colocadas, 39 llenadas, 114 tocadas sin llenarse (sorteo 30%), 148 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 13 | 98.99c | 100.00% | 77.2-100.0% | +1.01 pts | $+6.72 | 0.20 |
| deportes_previo | 10 | 97.98c | 100.00% | 72.2-100.0% | +2.02 pts | $+10.45 | 0.28 |
| otros_cierre | 13 | 99.07c | 100.00% | 77.2-100.0% | +0.93 pts | $+6.18 | 0.21 |
| post_fin_95_97 | 1 | 96.00c | 100.00% | 20.7-100.0% | +4.00 pts | $+2.09 | 1.00 |
| TOTAL | 37 | 98.67c | 100.00% | 90.6-100.0% | +1.33 pts | $+25.45 | 0.25 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $51.27 | 97.4c | 100.0c | deportes_previo |  | St. Louis Blues vs. Washington Capitals: O/U 2.5 |
| $51.27 | 99.7c | 99.7c | cripto_cierre |  | Will Ethereum reach $1,800 on December 19? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 3698 | abiertas: 301 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1274 | 98.77c | 99.84% | +1.07 pts | +0.85 a +1.29 | 2 |
| cripto_cierre | tocadas | 952 | 98.65c | 99.79% | +1.14 pts | +0.84 a +1.43 | 2 |
| deportes_previo | todas | 1975 | 98.18c | 98.89% | +0.71 pts | +0.25 a +1.17 | 22 |
| deportes_previo | tocadas | 1649 | 98.08c | 98.73% | +0.65 pts | +0.11 a +1.19 | 21 |
| otros_cierre | todas | 439 | 98.85c | 100.00% | +1.15 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 300 | 98.68c | 100.00% | +1.32 pts | +1.26 a +1.38 | 0 |
| post_fin_95_97 | todas | 10 | 96.14c | 100.00% | +3.86 pts | +3.46 a +4.26 | 0 |
| post_fin_95_97 | tocadas | 10 | 96.14c | 100.00% | +3.86 pts | +3.46 a +4.26 | 0 |
| TOTAL | todas | 3698 | 98.46c | 99.35% | +0.89 pts | +0.64 a +1.15 | 24 |
| TOTAL | tocadas | 2911 | 98.32c | 99.21% | +0.89 pts | +0.57 a +1.21 | 23 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: TOP Oss (-3.5)
- 98.7c -> pago 0.0 | deportes_previo | tocada | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.2c -> pago 0.0 | deportes_previo | tocada | Spread: Amed Sportif (-3.5)
- 98.0c -> pago 0.0 | deportes_previo | tocada | Spread: Magic (-25.5)
- 97.9c -> pago 0.0 | deportes_previo | tocada | Spread: Holstein Kiel (-3.5)

## Veredicto

Aun no hay veredicto: van 37 operaciones cerradas en 9.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
