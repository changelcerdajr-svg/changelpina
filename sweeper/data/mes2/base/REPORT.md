# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 12.2 de 28 | corridas: 302
- Capital inicial: $1,000.00 | valor actual: $1,049.67 | P&L: $+49.67 (+4.97%)
- Efectivo libre: $370.24 | en ordenes abiertas: $367.21 (7) | en posiciones: $312.51 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 455 colocadas, 73 llenadas, 191 tocadas sin llenarse (sorteo 30%), 184 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 24 | 98.91c | 100.00% | 86.2-100.0% | +1.09 pts | $+13.53 | 0.20 |
| deportes_previo | 24 | 98.03c | 100.00% | 86.2-100.0% | +1.97 pts | $+24.76 | 0.26 |
| otros_cierre | 17 | 99.15c | 100.00% | 81.6-100.0% | +0.85 pts | $+7.43 | 0.23 |
| post_fin_95_97 | 2 | 96.00c | 100.00% | 34.2-100.0% | +4.00 pts | $+4.25 | 0.77 |
| TOTAL | 67 | 98.57c | 100.00% | 94.6-100.0% | +1.43 pts | $+49.96 | 0.24 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $52.23 | 96.9c | 99.9c | post_fin_95_97 |  | Will the highest temperature in Los Angeles be between 62°F and 63°F on December |
| $51.95 | 99.6c | 99.9c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 22, 2026? |
| $52.01 | 99.4c | 96.7c | cripto_cierre |  | Will the next GPT Sol model (6.3+) be released on December 22, 2026? |
| $52.45 | 97.3c | 95.6c | deportes_previo |  | Alabama State Hornets vs. Hawaii Rainbow Warriors |
| $51.71 | 99.5c | 99.8c | cripto_cierre |  | Will Bitcoin reach $51,000 on December 22? |
| $52.17 | 97.0c | 97.4c | deportes_previo |  | Spread: BG Pathum United (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4817 | abiertas: 256 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1716 | 98.76c | 99.65% | +0.89 pts | +0.61 a +1.17 | 6 |
| cripto_cierre | tocadas | 1260 | 98.64c | 99.52% | +0.89 pts | +0.51 a +1.27 | 6 |
| deportes_previo | todas | 2521 | 98.12c | 98.79% | +0.67 pts | +0.25 a +1.09 | 32 |
| deportes_previo | tocadas | 2122 | 98.03c | 98.61% | +0.58 pts | +0.09 a +1.07 | 31 |
| otros_cierre | todas | 554 | 98.86c | 100.00% | +1.14 pts | +1.09 a +1.20 | 0 |
| otros_cierre | tocadas | 367 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| post_fin_95_97 | todas | 26 | 96.21c | 100.00% | +3.79 pts | +3.57 a +4.01 | 0 |
| post_fin_95_97 | tocadas | 21 | 96.20c | 100.00% | +3.80 pts | +3.57 a +4.04 | 0 |
| TOTAL | todas | 4817 | 98.42c | 99.24% | +0.82 pts | +0.58 a +1.06 | 38 |
| TOTAL | tocadas | 3770 | 98.28c | 99.06% | +0.77 pts | +0.47 a +1.08 | 37 |

Peores casos del registro sombra:

- 99.2c -> pago 0.0 | deportes_previo | tocada | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.0c -> pago 0.0 | deportes_previo | tocada | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: Rīga FC (-3.5)
- 98.9c -> pago 0.0 | deportes_previo | tocada | Spread: TOP Oss (-3.5)
- 98.8c -> pago 0.0 | cripto_cierre | tocada | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | deportes_previo | tocada | Esperance Sportive de Tunis vs. Atletico Petroleos de Luanda: O/U 6.5
- 98.6c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin reach $49,000 on December 22?
- 98.5c -> pago 0.0 | cripto_cierre | tocada | Bitcoin Up or Down - December 10, 7:10PM-7:15PM ET
- 98.4c -> pago 0.0 | cripto_cierre | tocada | SpaceX (SPCX) Up or Down - December 21, 12:15PM-12:30PM ET

## Veredicto

Aun no hay veredicto: van 67 operaciones cerradas en 12.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
