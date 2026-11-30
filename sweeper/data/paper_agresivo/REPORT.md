# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 17.2 de 28 | corridas: 412
- Capital inicial: $1,000.00 | valor actual: $816.79 | P&L: $-183.21 (-18.32%)
- Efectivo libre: $0.00 | en ordenes abiertas: $189.17 (4) | en posiciones: $630.25 (10)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $214.40 en 3 posiciones
- Ordenes virtuales: 805 colocadas, 360 llenadas, 349 tocadas sin llenarse (sorteo 30%), 92 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 5 | 98.28c | 100.00% | 56.6-100.0% | +1.72 pts | $+7.94 | 0.97 |
| cripto_cierre | 91 | 98.87c | 100.00% | 95.9-100.0% | +1.13 pts | $+69.22 | 0.16 |
| deportes_previo | 193 | 97.99c | 96.12% | 93.4-98.6% | -1.87 pts | $-284.68 | 0.24 |
| otros_cierre | 55 | 99.56c | 100.00% | 93.5-100.0% | +0.44 pts | $+16.11 | 0.34 |
| post_fin_90_97 | 6 | 95.87c | 100.00% | 61.0-100.0% | +4.13 pts | $+10.83 | 0.63 |
| TOTAL | 350 | 98.42c | 97.72% | 96.3-99.2% | -0.69 pts | $-180.59 | 0.25 |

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
| $91.77 | 99.8c | 99.7c | otros_cierre | si | Pakistan military action against Afghanistan by November 15, 2026? |
| $35.36 | 99.8c | 98.1c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $4.5m and $5.5m at auction? |
| $87.27 | 99.8c | 98.3c | otros_cierre | si | Will Mark Rothko's “Untitled” sell for between $3.5m and $4.5m at auction? |
| $53.43 | 99.2c | 98.4c | otros_cierre |  | Will "Hershey" 5-Day Opening Weekend Box Office be between 5m and 6m? |
| $23.83 | 98.4c | 99.0c | deportes_previo |  | Spread: FSK Bukovyna Chernivtsi (-1.5) |
| $58.52 | 99.7c | 99.7c | otros_cierre |  | Will OpenAI’s valuation be between $900B and $1.00T at the end of November 2026? |
| $81.60 | 97.1c | 97.2c | deportes_previo |  | Spread: US Lecce (-2.5) |
| $37.70 | 99.3c | 99.3c | deportes_previo |  | Spread: US Lecce (-3.5) |
| $81.62 | 98.4c | 98.0c | deportes_previo |  | Spread: US Grosseto (-2.5) |
| $79.14 | 95.0c | 95.0c | deportes_previo |  | Spread: Latina Calcio (-3.5) |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 21801 | abiertas: 3194 | abiertas mas de 7 dias despues de su fecha de fin: 11

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5842 | 98.80c | 98.92% | +0.12 pts | -0.14 a +0.39 | 63 |
| clima_cierre | tocadas | 5447 | 98.83c | 98.84% | +0.02 pts | -0.27 a +0.30 | 63 |
| cripto_cierre | todas | 2737 | 98.57c | 98.36% | -0.21 pts | -0.69 a +0.26 | 45 |
| cripto_cierre | tocadas | 2496 | 98.64c | 98.20% | -0.44 pts | -0.96 a +0.07 | 45 |
| deportes_previo | todas | 10591 | 98.04c | 97.21% | -0.83 pts | -1.14 a -0.52 | 311 |
| deportes_previo | tocadas | 10348 | 98.07c | 97.19% | -0.89 pts | -1.20 a -0.57 | 306 |
| otros_cierre | todas | 2202 | 98.92c | 97.87% | -1.05 pts | -1.65 a -0.45 | 47 |
| otros_cierre | tocadas | 2028 | 98.87c | 97.68% | -1.19 pts | -1.84 a -0.54 | 47 |
| post_fin_90_97 | todas | 429 | 94.09c | 92.77% | -1.32 pts | -3.74 a +1.11 | 31 |
| post_fin_90_97 | tocadas | 361 | 94.17c | 91.41% | -2.76 pts | -5.62 a +0.10 | 31 |
| TOTAL | todas | 21801 | 98.32c | 97.79% | -0.53 pts | -0.72 a -0.34 | 497 |
| TOTAL | tocadas | 20680 | 98.35c | 97.69% | -0.66 pts | -0.86 a -0.46 | 492 |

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

Aun no hay veredicto: van 350 operaciones cerradas en 17.2 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
