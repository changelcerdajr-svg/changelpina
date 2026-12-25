# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 14.7 de 28 | corridas: 371
- Capital inicial: $1,000.00 | valor actual: $1,004.27 | P&L: $+4.27 (+0.43%)
- Efectivo libre: $301.52 | en ordenes abiertas: $552.31 (11) | en posiciones: $150.54 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 597 colocadas, 92 llenadas, 216 tocadas sin llenarse (sorteo 30%), 278 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 15 | 98.62c | 93.10% | 70.2-98.8% | -5.52 pts | $-41.53 | 0.85 |
| cripto_cierre | 26 | 99.04c | 100.00% | 87.1-100.0% | +0.96 pts | $+12.57 | 0.21 |
| deportes_ganador | 26 | 98.14c | 100.00% | 87.1-100.0% | +1.86 pts | $+24.53 | 0.49 |
| otros_cierre | 22 | 99.17c | 100.00% | 85.1-100.0% | +0.83 pts | $+8.80 | 0.71 |
| TOTAL | 89 | 98.73c | 98.84% | 93.9-99.8% | +0.10 pts | $+4.37 | 0.52 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.13 | 99.7c | 99.6c | clima_cierre |  | Will the highest temperature in Paris be 15°C on December 25? |
| $50.20 | 99.8c | 99.7c | otros_cierre |  | Will "All I Want For Christmas Is You - Mariah Carey" be the #1 song this week? |
| $50.21 | 99.6c | 99.7c | clima_cierre |  | Will the highest temperature in London be 10°C on December 26? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6370 | abiertas: 644 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 3047 | 99.00c | 99.18% | +0.18 pts | -0.14 a +0.50 | 25 |
| clima_cierre | tocadas | 1670 | 98.75c | 98.56% | -0.19 pts | -0.76 a +0.38 | 24 |
| cripto_cierre | todas | 2247 | 98.78c | 99.64% | +0.87 pts | +0.62 a +1.11 | 8 |
| cripto_cierre | tocadas | 1586 | 98.66c | 99.50% | +0.84 pts | +0.49 a +1.19 | 8 |
| deportes_ganador | todas | 352 | 98.41c | 99.43% | +1.02 pts | +0.23 a +1.81 | 2 |
| deportes_ganador | tocadas | 253 | 98.26c | 99.60% | +1.35 pts | +0.57 a +2.13 | 1 |
| otros_cierre | todas | 724 | 98.87c | 100.00% | +1.13 pts | +1.08 a +1.17 | 0 |
| otros_cierre | tocadas | 503 | 98.70c | 100.00% | +1.30 pts | +1.25 a +1.35 | 0 |
| TOTAL | todas | 6370 | 98.88c | 99.45% | +0.58 pts | +0.39 a +0.76 | 35 |
| TOTAL | tocadas | 4012 | 98.68c | 99.18% | +0.50 pts | +0.22 a +0.78 | 33 |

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

Aun no hay veredicto: van 89 operaciones cerradas en 14.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
