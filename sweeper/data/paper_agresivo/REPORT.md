# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 18.2 de 28 | corridas: 437
- Capital inicial: $1,000.00 | valor actual: $846.58 | P&L: $-153.42 (-15.34%)
- Efectivo libre: $0.43 | en ordenes abiertas: $279.98 (4) | en posiciones: $566.34 (7)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 869 colocadas, 385 llenadas, 381 tocadas sin llenarse (sorteo 30%), 99 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 97 | 98.89c | 100.00% | 96.2-100.0% | +1.11 pts | $+72.96 | 0.16 |
| deportes_previo | 207 | 97.96c | 96.31% | 93.8-98.7% | -1.65 pts | $-263.56 | 0.23 |
| otros_cierre | 63 | 99.56c | 100.00% | 94.3-100.0% | +0.44 pts | $+18.58 | 0.99 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 378 | 98.42c | 97.87% | 96.6-99.3% | -0.55 pts | $-153.24 | 0.36 |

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
| $84.68 | 94.0c | 94.0c | post_fin_90_97 |  | Will the highest temperature in Dallas be between 68-69°F on December 1? |
| $84.56 | 97.8c | 97.9c | deportes_previo |  | Spread: SD Huesca (-2.5) |
| $84.68 | 96.9c | 96.9c | deportes_previo |  | Spread: Wales (-1.5) |
| $84.56 | 97.9c | 97.7c | cripto_cierre |  | Microsoft (MSFT) Up or Down on December 1? |
| $84.68 | 98.9c | 98.9c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $84.68 | 96.4c | 96.4c | otros_cierre |  | Will Jensen Huang say "Apology" during his GTC Washington, D.C. keynote? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 23987 | abiertas: 2208 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6240 | 98.80c | 98.94% | +0.14 pts | -0.11 a +0.40 | 66 |
| clima_cierre | tocadas | 5816 | 98.83c | 98.87% | +0.04 pts | -0.23 a +0.31 | 66 |
| cripto_cierre | todas | 2969 | 98.56c | 98.48% | -0.08 pts | -0.52 a +0.36 | 45 |
| cripto_cierre | tocadas | 2686 | 98.62c | 98.32% | -0.30 pts | -0.78 a +0.18 | 45 |
| deportes_previo | todas | 11018 | 98.05c | 97.20% | -0.85 pts | -1.15 a -0.55 | 327 |
| deportes_previo | tocadas | 10757 | 98.08c | 97.18% | -0.91 pts | -1.21 a -0.60 | 322 |
| otros_cierre | todas | 3269 | 99.01c | 98.56% | -0.45 pts | -0.86 a -0.05 | 47 |
| otros_cierre | tocadas | 2825 | 98.93c | 98.34% | -0.59 pts | -1.06 a -0.13 | 47 |
| post_fin_90_97 | todas | 491 | 94.00c | 93.69% | -0.31 pts | -2.45 a +1.82 | 31 |
| post_fin_90_97 | tocadas | 418 | 94.07c | 92.58% | -1.48 pts | -3.97 a +1.01 | 31 |
| TOTAL | todas | 23987 | 98.36c | 97.93% | -0.43 pts | -0.61 a -0.25 | 516 |
| TOTAL | tocadas | 22502 | 98.37c | 97.81% | -0.56 pts | -0.75 a -0.37 | 511 |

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

Aun no hay veredicto: van 378 operaciones cerradas en 18.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
