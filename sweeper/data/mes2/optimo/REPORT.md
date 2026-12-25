# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 14.2 de 28 | corridas: 358
- Capital inicial: $1,000.00 | valor actual: $1,004.01 | P&L: $+4.01 (+0.40%)
- Efectivo libre: $356.85 | en ordenes abiertas: $500.58 (10) | en posiciones: $146.24 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 577 colocadas, 90 llenadas, 205 tocadas sin llenarse (sorteo 30%), 272 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 15 | 98.62c | 93.10% | 70.2-98.8% | -5.52 pts | $-41.53 | 0.85 |
| cripto_cierre | 25 | 99.04c | 100.00% | 86.7-100.0% | +0.96 pts | $+12.05 | 0.20 |
| deportes_ganador | 26 | 98.14c | 100.00% | 87.1-100.0% | +1.86 pts | $+24.53 | 0.49 |
| otros_cierre | 21 | 99.14c | 100.00% | 84.5-100.0% | +0.86 pts | $+8.60 | 0.72 |
| TOTAL | 87 | 98.72c | 98.81% | 93.8-99.8% | +0.09 pts | $+3.66 | 0.53 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $49.77 | 99.6c | 99.8c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 24, 2026? |
| $46.33 | 98.9c | 99.6c | cripto_cierre |  | Will the next GPT Sol model (6.3+) be released on December 24, 2026? |
| $50.13 | 99.7c | 99.6c | clima_cierre |  | Will the highest temperature in Paris be 15°C on December 25? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6115 | abiertas: 532 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 2897 | 99.01c | 99.14% | +0.13 pts | -0.21 a +0.46 | 25 |
| clima_cierre | tocadas | 1577 | 98.75c | 98.48% | -0.28 pts | -0.88 a +0.33 | 24 |
| cripto_cierre | todas | 2173 | 98.77c | 99.63% | +0.86 pts | +0.60 a +1.11 | 8 |
| cripto_cierre | tocadas | 1544 | 98.66c | 99.48% | +0.82 pts | +0.46 a +1.18 | 8 |
| deportes_ganador | todas | 346 | 98.39c | 99.42% | +1.03 pts | +0.23 a +1.83 | 2 |
| deportes_ganador | tocadas | 251 | 98.25c | 99.60% | +1.35 pts | +0.56 a +2.14 | 1 |
| otros_cierre | todas | 699 | 98.86c | 100.00% | +1.14 pts | +1.10 a +1.19 | 0 |
| otros_cierre | tocadas | 494 | 98.70c | 100.00% | +1.30 pts | +1.25 a +1.35 | 0 |
| TOTAL | todas | 6115 | 98.87c | 99.43% | +0.56 pts | +0.37 a +0.74 | 35 |
| TOTAL | tocadas | 3866 | 98.68c | 99.15% | +0.47 pts | +0.18 a +0.76 | 33 |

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

Aun no hay veredicto: van 87 operaciones cerradas en 14.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
