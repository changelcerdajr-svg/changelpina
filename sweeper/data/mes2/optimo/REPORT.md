# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 12.3 de 28 | corridas: 304
- Capital inicial: $1,000.00 | valor actual: $993.66 | P&L: $-6.34 (-0.63%)
- Efectivo libre: $349.92 | en ordenes abiertas: $496.24 (10) | en posiciones: $148.79 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 499 colocadas, 75 llenadas, 172 tocadas sin llenarse (sorteo 30%), 242 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 11 | 98.50c | 90.54% | 62.3-98.4% | -7.96 pts | $-43.65 | 0.85 |
| cripto_cierre | 22 | 99.04c | 100.00% | 85.1-100.0% | +0.96 pts | $+10.69 | 0.20 |
| deportes_ganador | 23 | 98.12c | 100.00% | 85.7-100.0% | +1.88 pts | $+21.94 | 0.47 |
| otros_cierre | 16 | 99.21c | 100.00% | 80.6-100.0% | +0.79 pts | $+5.97 | 0.87 |
| TOTAL | 72 | 98.69c | 98.56% | 92.5-99.8% | -0.14 pts | $-5.04 | 0.54 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.57 | 99.4c | 96.7c | cripto_cierre |  | Will the next GPT Sol model (6.3+) be released on December 22, 2026? |
| $49.57 | 99.6c | 99.5c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 23? |
| $49.65 | 98.5c | 98.7c | clima_cierre |  | Will the highest temperature in London be 14°C on December 23? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 5234 | abiertas: 424 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2450 | 99.00c | 99.06% | +0.06 pts | -0.32 a +0.44 | 23 |
| clima_cierre | tocadas | 1274 | 98.74c | 98.27% | -0.46 pts | -1.17 a +0.25 | 22 |
| cripto_cierre | todas | 1902 | 98.78c | 99.68% | +0.90 pts | +0.65 a +1.16 | 6 |
| cripto_cierre | tocadas | 1369 | 98.67c | 99.56% | +0.90 pts | +0.55 a +1.25 | 6 |
| deportes_ganador | todas | 336 | 98.41c | 99.40% | +1.00 pts | +0.17 a +1.82 | 2 |
| deportes_ganador | tocadas | 244 | 98.26c | 99.59% | +1.33 pts | +0.51 a +2.14 | 1 |
| otros_cierre | todas | 546 | 98.86c | 100.00% | +1.14 pts | +1.08 a +1.19 | 0 |
| otros_cierre | tocadas | 364 | 98.67c | 100.00% | +1.33 pts | +1.27 a +1.39 | 0 |
| TOTAL | todas | 5234 | 98.87c | 99.41% | +0.54 pts | +0.33 a +0.75 | 31 |
| TOTAL | tocadas | 3251 | 98.66c | 99.11% | +0.44 pts | +0.12 a +0.77 | 29 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.8c -> pago 0.0 | cripto_cierre | tocada | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.7c -> pago 0.0 | deportes_ganador | tocada | Chattanooga Mocs vs. Alabama Crimson Tide (W)
- 98.6c -> pago 0.0 | cripto_cierre | tocada | Will Bitcoin reach $49,000 on December 22?

## Veredicto

Aun no hay veredicto: van 72 operaciones cerradas en 12.3 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
