# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 19.0 de 28 | corridas: 456
- Capital inicial: $1,000.00 | valor actual: $788.28 | P&L: $-211.72 (-21.17%)
- Efectivo libre: $0.00 | en ordenes abiertas: $423.97 (8) | en posiciones: $444.30 (8)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 901 colocadas, 397 llenadas, 394 tocadas sin llenarse (sorteo 30%), 102 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 99 | 98.84c | 100.00% | 96.3-100.0% | +1.16 pts | $+78.28 | 0.16 |
| deportes_previo | 213 | 97.95c | 96.41% | 94.0-98.7% | -1.54 pts | $-253.07 | 0.23 |
| otros_cierre | 65 | 99.56c | 100.00% | 94.4-100.0% | +0.44 pts | $+18.89 | 0.97 |
| post_fin_90_97 | 7 | 95.40c | 100.00% | 64.6-100.0% | +4.60 pts | $+16.23 | 0.62 |
| TOTAL | 389 | 98.39c | 97.93% | 96.7-99.3% | -0.46 pts | $-131.72 | 0.35 |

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
| $84.68 | 98.9c | 96.2c | otros_cierre |  | Will Jensen Huang say "Million" or "Billion" or "Trillion" 30+ times during his  |
| $84.68 | 96.4c | 96.9c | otros_cierre |  | Will Jensen Huang say "Apology" during his GTC Washington, D.C. keynote? |
| $85.94 | 98.3c | 53.4c | deportes_previo |  | Spread: Jeonbuk FC (-3.5) |
| $7.81 | 98.6c | 98.5c | deportes_previo |  | Spread: Gamba Osaka (-3.5) |
| $79.41 | 97.8c | 50.0c | deportes_previo |  | Jeonbuk FC vs. Gamba Osaka: O/U 6.5 |
| $35.50 | 95.0c | 95.0c | deportes_previo |  | Spread: Persib Bandung (-3.5) |
| $7.77 | 99.8c | 99.8c | deportes_previo |  | Spread: Safa (-2.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 25104 | abiertas: 2002 | abiertas mas de 7 dias despues de su fecha de fin: 6

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 6498 | 98.80c | 98.95% | +0.16 pts | -0.09 a +0.40 | 68 |
| clima_cierre | tocadas | 6061 | 98.83c | 98.88% | +0.05 pts | -0.21 a +0.32 | 68 |
| cripto_cierre | todas | 3054 | 98.56c | 98.46% | -0.10 pts | -0.53 a +0.34 | 47 |
| cripto_cierre | tocadas | 2761 | 98.62c | 98.30% | -0.32 pts | -0.80 a +0.16 | 47 |
| deportes_previo | todas | 11578 | 98.05c | 97.23% | -0.83 pts | -1.12 a -0.53 | 342 |
| deportes_previo | tocadas | 11307 | 98.09c | 97.21% | -0.89 pts | -1.18 a -0.59 | 337 |
| otros_cierre | todas | 3483 | 99.02c | 98.62% | -0.40 pts | -0.79 a -0.02 | 48 |
| otros_cierre | tocadas | 2991 | 98.94c | 98.40% | -0.54 pts | -0.99 a -0.09 | 48 |
| post_fin_90_97 | todas | 491 | 94.00c | 93.69% | -0.31 pts | -2.45 a +1.82 | 31 |
| post_fin_90_97 | tocadas | 418 | 94.07c | 92.58% | -1.48 pts | -3.97 a +1.01 | 31 |
| TOTAL | todas | 25104 | 98.36c | 97.95% | -0.41 pts | -0.59 a -0.24 | 536 |
| TOTAL | tocadas | 23538 | 98.38c | 97.83% | -0.54 pts | -0.73 a -0.36 | 531 |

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

Aun no hay veredicto: van 389 operaciones cerradas en 19.0 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
