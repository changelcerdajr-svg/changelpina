# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 18.1 de 28 | corridas: 434
- Capital inicial: $1,000.00 | valor actual: $835.52 | P&L: $-164.48 (-16.45%)
- Efectivo libre: $0.00 | en ordenes abiertas: $317.65 (5) | en posiciones: $521.44 (9)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 854 colocadas, 379 llenadas, 376 tocadas sin llenarse (sorteo 30%), 94 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 96 | 98.90c | 100.00% | 96.2-100.0% | +1.10 pts | $+71.89 | 0.16 |
| deportes_previo | 203 | 97.96c | 96.26% | 93.7-98.6% | -1.70 pts | $-268.60 | 0.23 |
| otros_cierre | 60 | 99.57c | 100.00% | 94.0-100.0% | +0.43 pts | $+17.03 | 1.03 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 370 | 98.42c | 97.83% | 96.5-99.3% | -0.59 pts | $-160.91 | 0.36 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-99.67 | 97.3c | 0.0 | deportes_previo | Spread: CF Cruz Azul (-3.5) |
| $-98.93 | 97.3c | 0.0 | deportes_previo | Spread: Kuwait (-2.5) |
| $-95.89 | 97.4c | 0.0 | deportes_previo | FC Schalke 04 vs. VfB Stuttgart: Neither team to score first? |
| $-95.66 | 97.6c | 0.0 | deportes_previo | Angers SCO vs. Racing Club de Lens: O/U 6.5 |
| $-91.92 | 95.0c | 0.0 | deportes_previo | Sudan vs. Senegal: O/U 5.5 |
| $-88.06 | 96.0c | 0.0 | deportes_previo | Spread: Pendikspor (-2.5) |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $58.52 | 99.7c | 99.7c | otros_cierre |  | Will OpenAI’s valuation be between $900B and $1.00T at the end of November 2026? |
| $83.52 | 99.8c | 95.0c | deportes_previo |  | Spread: Imisli FK (-1.5) |
| $31.41 | 98.6c | 98.6c | deportes_previo |  | Spread: Buriram United (-3.5) |
| $83.85 | 95.0c | 95.0c | deportes_previo |  | Spread: Kyoto Sanga FC (-2.5) |
| $83.53 | 99.2c | 99.5c | otros_cierre |  | Will ISM Manufacturing PMI be below 52.0 in November? |
| $48.81 | 98.4c | 98.7c | otros_cierre |  | Will ISM Manufacturing PMI be between 52.0 and 52.9 in November? |
| $82.37 | 99.9c | 100.0c | otros_cierre |  | Will the US national average gas price be less than $3.4900 on December 1? |
| $34.72 | 97.0c | 97.0c | cripto_cierre |  | BNB Up or Down - December 1, 10:00AM-10:05AM ET |
| $14.72 | 99.9c | 100.0c | deportes_previo |  | Dota 2: Red John vs Troll Division (BO3) - Esports Pro Circuit  Group B |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 23740 | abiertas: 2201 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6140 | 98.80c | 98.94% | +0.14 pts | -0.11 a +0.40 | 65 |
| clima_cierre | tocadas | 5728 | 98.83c | 98.87% | +0.03 pts | -0.24 a +0.31 | 65 |
| cripto_cierre | todas | 2893 | 98.56c | 98.44% | -0.12 pts | -0.56 a +0.33 | 45 |
| cripto_cierre | tocadas | 2611 | 98.62c | 98.28% | -0.34 pts | -0.84 a +0.15 | 45 |
| deportes_previo | todas | 10995 | 98.05c | 97.19% | -0.85 pts | -1.16 a -0.55 | 327 |
| deportes_previo | tocadas | 10736 | 98.08c | 97.17% | -0.91 pts | -1.22 a -0.60 | 322 |
| otros_cierre | todas | 3221 | 99.02c | 98.54% | -0.48 pts | -0.90 a -0.07 | 47 |
| otros_cierre | tocadas | 2784 | 98.94c | 98.31% | -0.63 pts | -1.11 a -0.15 | 47 |
| post_fin_90_97 | todas | 491 | 94.00c | 93.69% | -0.31 pts | -2.45 a +1.82 | 31 |
| post_fin_90_97 | tocadas | 418 | 94.07c | 92.58% | -1.48 pts | -3.97 a +1.01 | 31 |
| TOTAL | todas | 23740 | 98.35c | 97.91% | -0.44 pts | -0.62 a -0.27 | 515 |
| TOTAL | tocadas | 22277 | 98.37c | 97.79% | -0.58 pts | -0.77 a -0.39 | 510 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Latina Calcio (-3.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Denmark (-2.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Spread: Grizzlies (-30.5)
- 99.8c -> pago 0.0 | deportes_previo | tocada | Union San Felipe vs. Union Espanola: O/U 6.5
- 99.8c -> pago 0.0 | deportes_previo | tocada | Will Drew Sample score the first touchdown?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will "Heartland" be the top global Netflix movie this week?
- 99.8c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Kuala Lumpur be 27°C on November 19?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) close above $280 on November 19?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Google (GOOGL) finish week of November 16 above $270?
- 99.8c -> pago 0.0 | otros_cierre | tocada | Will Amazon (AMZN) close at $245-$250 on the final day of trading of the week of Nov 16 – 

## Veredicto

Aun no hay veredicto: van 370 operaciones cerradas en 18.1 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
