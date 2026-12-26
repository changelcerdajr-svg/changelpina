# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 15.5 de 28 | corridas: 392
- Capital inicial: $1,000.00 | valor actual: $1,005.47 | P&L: $+5.47 (+0.55%)
- Efectivo libre: $352.41 | en ordenes abiertas: $502.64 (10) | en posiciones: $150.70 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 621 colocadas, 97 llenadas, 226 tocadas sin llenarse (sorteo 30%), 288 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 16 | 98.69c | 93.54% | 71.7-98.9% | -5.15 pts | $-41.38 | 0.85 |
| cripto_cierre | 27 | 99.06c | 100.00% | 87.5-100.0% | +0.94 pts | $+12.72 | 0.21 |
| deportes_ganador | 27 | 98.16c | 100.00% | 87.5-100.0% | +1.84 pts | $+25.30 | 0.48 |
| otros_cierre | 24 | 99.21c | 100.00% | 86.2-100.0% | +0.79 pts | $+9.11 | 0.67 |
| TOTAL | 94 | 98.77c | 98.90% | 94.2-99.8% | +0.13 pts | $+5.74 | 0.51 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.21 | 99.6c | 99.7c | clima_cierre |  | Will the highest temperature in London be 10°C on December 26? |
| $50.21 | 99.7c | 99.2c | clima_cierre |  | Will the highest temperature in London be 11°C on December 26? |
| $50.28 | 99.6c | 99.5c | otros_cierre |  | Will the next Gemini Carbon model (4.1+) be released on December 26, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 6692 | abiertas: 631 | abiertas mas de 7 dias despues de su fecha de fin: 1

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 3249 | 99.01c | 99.14% | +0.13 pts | -0.18 a +0.45 | 28 |
| clima_cierre | tocadas | 1787 | 98.76c | 98.55% | -0.22 pts | -0.77 a +0.34 | 26 |
| cripto_cierre | todas | 2329 | 98.77c | 99.66% | +0.89 pts | +0.65 a +1.13 | 8 |
| cripto_cierre | tocadas | 1654 | 98.65c | 99.52% | +0.87 pts | +0.53 a +1.20 | 8 |
| deportes_ganador | todas | 355 | 98.41c | 99.44% | +1.03 pts | +0.25 a +1.81 | 2 |
| deportes_ganador | tocadas | 256 | 98.26c | 99.61% | +1.35 pts | +0.58 a +2.12 | 1 |
| otros_cierre | todas | 759 | 98.89c | 100.00% | +1.11 pts | +1.07 a +1.15 | 0 |
| otros_cierre | tocadas | 518 | 98.72c | 100.00% | +1.28 pts | +1.23 a +1.33 | 0 |
| TOTAL | todas | 6692 | 98.88c | 99.43% | +0.55 pts | +0.37 a +0.73 | 38 |
| TOTAL | tocadas | 4215 | 98.68c | 99.17% | +0.49 pts | +0.21 a +0.76 | 35 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | tocada | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Shanghai be 9°C on December 17?
- 99.1c -> pago 0.0 | clima_cierre | no tocada | Will the highest temperature in Paris be 11°C on December 25?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.9c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in New York City be between 52°F and 53°F on December 25?
- 98.8c -> pago 0.0 | cripto_cierre | tocada | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?

## Veredicto

Aun no hay veredicto: van 94 operaciones cerradas en 15.5 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
