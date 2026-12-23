# Sweeper de Polymarket: reporte del simulador de papel (perfil base)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:13:52Z | dias corridos: 12.3 de 28 | corridas: 304
- Capital inicial: $1,000.00 | valor actual: $1,051.58 | P&L: $+51.58 (+5.16%)
- Efectivo libre: $369.63 | en ordenes abiertas: $419.79 (8) | en posiciones: $260.80 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 456 colocadas, 73 llenadas, 191 tocadas sin llenarse (sorteo 30%), 184 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 25 | 98.94c | 100.00% | 86.7-100.0% | +1.06 pts | $+13.79 | 0.20 |
| deportes_previo | 24 | 98.03c | 100.00% | 86.2-100.0% | +1.97 pts | $+24.76 | 0.26 |
| otros_cierre | 17 | 99.15c | 100.00% | 81.6-100.0% | +0.85 pts | $+7.43 | 0.23 |
| post_fin_95_97 | 2 | 96.00c | 100.00% | 34.2-100.0% | +4.00 pts | $+4.25 | 0.77 |
| TOTAL | 68 | 98.58c | 100.00% | 94.7-100.0% | +1.42 pts | $+50.22 | 0.24 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $52.23 | 96.9c | 99.9c | post_fin_95_97 |  | Will the highest temperature in Los Angeles be between 62°F and 63°F on December |
| $51.95 | 99.6c | 99.9c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 22, 2026? |
| $52.01 | 99.4c | 96.7c | cripto_cierre |  | Will the next GPT Sol model (6.3+) be released on December 22, 2026? |
| $52.45 | 97.3c | 98.9c | deportes_previo |  | Alabama State Hornets vs. Hawaii Rainbow Warriors |
| $52.17 | 97.0c | 97.4c | deportes_previo |  | Spread: BG Pathum United (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 4874 | abiertas: 234 | abiertas mas de 7 dias despues de su fecha de fin: 2

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| cripto_cierre | todas | 1755 | 98.75c | 99.60% | +0.85 pts | +0.55 a +1.14 | 7 |
| cripto_cierre | tocadas | 1293 | 98.63c | 99.46% | +0.83 pts | +0.43 a +1.23 | 7 |
| deportes_previo | todas | 2535 | 98.12c | 98.80% | +0.68 pts | +0.26 a +1.10 | 32 |
| deportes_previo | tocadas | 2134 | 98.03c | 98.62% | +0.59 pts | +0.10 a +1.08 | 31 |
| otros_cierre | todas | 557 | 98.86c | 100.00% | +1.14 pts | +1.09 a +1.19 | 0 |
| otros_cierre | tocadas | 368 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| post_fin_95_97 | todas | 27 | 96.23c | 100.00% | +3.77 pts | +3.55 a +3.98 | 0 |
| post_fin_95_97 | tocadas | 22 | 96.23c | 100.00% | +3.77 pts | +3.54 a +4.01 | 0 |
| TOTAL | todas | 4874 | 98.42c | 99.23% | +0.81 pts | +0.57 a +1.05 | 39 |
| TOTAL | tocadas | 3817 | 98.28c | 99.04% | +0.76 pts | +0.45 a +1.07 | 38 |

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

Aun no hay veredicto: van 68 operaciones cerradas en 12.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
