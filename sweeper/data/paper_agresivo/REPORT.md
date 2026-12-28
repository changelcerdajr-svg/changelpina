# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-11-13T13:15:42Z | dias corridos: 44.5 de 28 | corridas: 1114
- Dias efectivos (con datos para ver llenados): 25.5 de 28.0
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Capital inicial: $1,000.00 | valor actual: $1,101.90 | P&L: $+101.90 (+10.19%)
- Efectivo libre: $881.01 | en ordenes abiertas: $0.00 (0) | en posiciones: $221.83 (3)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $221.83 en 3 posiciones
- Ordenes virtuales: 1359 colocadas, 581 llenadas, 608 tocadas sin llenarse (sorteo 50%), 170 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 9 | 98.32c | 100.00% | 70.1-100.0% | +1.68 pts | $+10.75 | 0.80 |
| cripto_cierre | 147 | 98.76c | 100.00% | 97.5-100.0% | +1.24 pts | $+126.95 | 0.15 |
| deportes_previo | 313 | 97.96c | 97.58% | 95.9-99.1% | -0.38 pts | $-92.87 | 0.25 |
| otros_cierre | 100 | 99.52c | 100.00% | 96.3-100.0% | +0.48 pts | $+30.90 | 1.08 |
| post_fin_90_97 | 9 | 95.09c | 100.00% | 70.1-100.0% | +4.91 pts | $+27.10 | 0.69 |
| TOTAL | 578 | 98.37c | 98.62% | 97.8-99.5% | +0.25 pts | $+102.84 | 0.38 |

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
| $106.29 | 99.8c | 99.9c | otros_cierre | si | Will Sadie Sink be the #1 searched actor on Google this year? |
| $87.92 | 97.9c | 98.1c | otros_cierre | si | Will Inde Navarrette rank in Google’s Top 5 Most Searched Actors of 2026? |
| $27.61 | 98.3c | 94.1c | otros_cierre | si | Will Jaafar Jackson rank in Google’s Top 5 Most Searched Actors of 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 40241 | sin dato: 0 | abiertas: 17 | abiertas mas de 7 dias despues de su fecha de fin: 17
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 10847 | 76 | 98.83c | 98.88% | +0.04 pts | -0.13 a +0.22 | 122 |
| clima_cierre | tocadas | 10179 | 73 | 98.86c | 98.82% | -0.04 pts | -0.22 a +0.14 | 120 |
| cripto_cierre | todas | 4878 | 227 | 98.49c | 98.09% | -0.40 pts | -1.13 a +0.33 | 93 |
| cripto_cierre | tocadas | 4450 | 194 | 98.56c | 97.91% | -0.65 pts | -1.44 a +0.15 | 93 |
| deportes_previo | todas | 18752 | 610 | 98.07c | 97.16% | -0.90 pts | -1.22 a -0.59 | 565 |
| deportes_previo | tocadas | 18254 | 605 | 98.11c | 97.16% | -0.95 pts | -1.28 a -0.63 | 552 |
| otros_cierre | todas | 5133 | 137 | 98.96c | 98.75% | -0.20 pts | -0.85 a +0.45 | 64 |
| otros_cierre | tocadas | 4562 | 136 | 98.89c | 98.60% | -0.29 pts | -0.99 a +0.41 | 64 |
| post_fin_90_97 | todas | 631 | 97 | 93.94c | 94.14% | +0.20 pts | -2.31 a +2.70 | 37 |
| post_fin_90_97 | tocadas | 542 | 90 | 94.01c | 93.17% | -0.83 pts | -3.79 a +2.12 | 37 |
| TOTAL | todas | 40241 | 1052 | 98.37c | 97.89% | -0.48 pts | -0.69 a -0.27 | 881 |
| TOTAL | tocadas | 37987 | 1010 | 98.40c | 97.81% | -0.59 pts | -0.81 a -0.37 | 866 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | Spread: Latina Calcio (-3.5)
- 99.8c -> pago 0.0 | deportes_previo | Spread: Denmark (-2.5)
- 99.8c -> pago 0.0 | deportes_previo | Spread: Grizzlies (-30.5)
- 99.8c -> pago 0.0 | deportes_previo | Union San Felipe vs. Union Espanola: O/U 6.5
- 99.8c -> pago 0.0 | deportes_previo | Will Drew Sample score the first touchdown?
- 99.8c -> pago 0.0 | otros_cierre | Will "Heartland" be the top global Netflix movie this week?
- 99.8c -> pago 0.0 | clima_cierre | Will the highest temperature in Kuala Lumpur be 27°C on November 19?
- 99.8c -> pago 0.0 | otros_cierre | Will Google (GOOGL) close above $280 on November 19?
- 99.8c -> pago 0.0 | otros_cierre | Will Google (GOOGL) finish week of November 16 above $270?
- 99.8c -> pago 0.0 | otros_cierre | Will Amazon (AMZN) close at $245-$250 on the final day of trading of the week of Nov 16 – 

## Veredicto

No concluyente: este mes se simulo con el punto medio, no con ventas reales, y no hay recalculo.
