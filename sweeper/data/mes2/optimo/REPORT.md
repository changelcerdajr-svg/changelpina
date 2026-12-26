# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 15.2 de 28 | corridas: 384
- Capital inicial: $1,000.00 | valor actual: $1,005.14 | P&L: $+5.14 (+0.51%)
- Efectivo libre: $352.26 | en ordenes abiertas: $452.23 (9) | en posiciones: $200.90 (4)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 612 colocadas, 96 llenadas, 222 tocadas sin llenarse (sorteo 30%), 285 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 16 | 98.69c | 93.54% | 71.7-98.9% | -5.15 pts | $-41.38 | 0.85 |
| cripto_cierre | 26 | 99.04c | 100.00% | 87.1-100.0% | +0.96 pts | $+12.57 | 0.21 |
| deportes_ganador | 27 | 98.16c | 100.00% | 87.5-100.0% | +1.84 pts | $+25.30 | 0.48 |
| otros_cierre | 23 | 99.20c | 100.00% | 85.7-100.0% | +0.80 pts | $+8.90 | 0.69 |
| TOTAL | 92 | 98.75c | 98.88% | 94.1-99.8% | +0.12 pts | $+5.39 | 0.52 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.26 | 99.6c | 99.6c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 25, 2026? |
| $50.22 | 99.7c | 99.7c | cripto_cierre |  | Will Bitcoin reach $55,000 on December 25? |
| $50.21 | 99.6c | 99.7c | clima_cierre |  | Will the highest temperature in London be 10°C on December 26? |
| $50.21 | 99.7c | 99.2c | clima_cierre |  | Will the highest temperature in London be 11°C on December 26? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6548 | abiertas: 546 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 3158 | 99.01c | 99.18% | +0.17 pts | -0.14 a +0.48 | 26 |
| clima_cierre | tocadas | 1728 | 98.76c | 98.61% | -0.15 pts | -0.70 a +0.40 | 24 |
| cripto_cierre | todas | 2279 | 98.77c | 99.65% | +0.88 pts | +0.64 a +1.12 | 8 |
| cripto_cierre | tocadas | 1607 | 98.65c | 99.50% | +0.85 pts | +0.51 a +1.20 | 8 |
| deportes_ganador | todas | 355 | 98.41c | 99.44% | +1.03 pts | +0.25 a +1.81 | 2 |
| deportes_ganador | tocadas | 256 | 98.26c | 99.61% | +1.35 pts | +0.58 a +2.12 | 1 |
| otros_cierre | todas | 756 | 98.89c | 100.00% | +1.11 pts | +1.07 a +1.16 | 0 |
| otros_cierre | tocadas | 517 | 98.71c | 100.00% | +1.29 pts | +1.24 a +1.33 | 0 |
| TOTAL | todas | 6548 | 98.88c | 99.45% | +0.57 pts | +0.39 a +0.75 | 36 |
| TOTAL | tocadas | 4108 | 98.68c | 99.20% | +0.52 pts | +0.24 a +0.79 | 33 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 99.1c -> pago 0.0 | clima_cierre | no tocada | Will the highest temperature in Paris be 11°C on December 25?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.8c -> pago 0.0 | cripto_cierre | tocada | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.7c -> pago 0.0 | deportes_ganador | tocada | Chattanooga Mocs vs. Alabama Crimson Tide (W)

## Veredicto

Aun no hay veredicto: van 92 operaciones cerradas en 15.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
