# Sweeper de Polymarket: reporte del simulador de papel (perfil agresivo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:14:38Z | dias corridos: 21.4 de 28 | corridas: 554
- Dias efectivos (con datos para ver llenados): 16.7 de 21.4
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Capital inicial: $1,000.00 | valor actual: $653.95 | P&L: $-346.05 (-34.60%)
- Efectivo libre: $618.31 | en ordenes abiertas: $0.00 (0) | en posiciones: $35.82 (1)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $35.82 en 1 posiciones
- Ordenes virtuales: 365 colocadas, 118 llenadas, 129 tocadas sin llenarse (sorteo 50%), 113 expiradas, 0 sin dato

**SIMULACION DETENIDA: la perdida acumulada llego al 30%.**

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 31 | 99.04c | 90.25% | 75.1-96.7% | -8.79 pts | $-212.59 | 0.10 |
| deportes_previo | 55 | 97.61c | 94.40% | 85.1-98.1% | -3.21 pts | $-133.46 | 0.18 |
| otros_cierre | 28 | 99.75c | 100.00% | 87.9-100.0% | +0.25 pts | $+4.85 | 0.48 |
| post_fin_90_97 | 3 | 94.54c | 83.70% | 20.8-93.9% | -10.85 pts | $-4.67 | 0.36 |
| TOTAL | 117 | 98.51c | 94.51% | 88.2-97.1% | -3.99 pts | $-345.87 | 0.24 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-103.53 | 96.0c | 0.0 | cripto_cierre | BNB Up or Down - December 16, 7:00PM-7:05PM ET |
| $-94.88 | 95.0c | 0.0 | deportes_previo | CD Tondela leading at halftime? |
| $-88.52 | 97.3c | 0.0 | deportes_previo | Spread: Barletta Calcio (-2.5) |
| $-80.44 | 96.9c | 0.0 | cripto_cierre | Bitcoin Up or Down - December 19, 12:30PM-12:45PM ET |
| $-43.89 | 98.2c | 0.0 | cripto_cierre | XRP Up or Down - December 20, 4:00AM-4:05AM ET |
| $-39.83 | 97.6c | 0.0 | deportes_previo | Arema FC vs. Persib Bandung: O/U 6.5 |
| $-6.39 | 92.0c | 0.0 | post_fin_90_97 | Will the highest temperature in Miami be between 72-73°F on December 16? |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $35.82 | 99.7c | 99.2c | otros_cierre | si | Will the next Meta Muse Spark model be released on December 18, 2026? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 14440 | sin dato: 0 | abiertas: 10 | abiertas mas de 7 dias despues de su fecha de fin: 10
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 3973 | 33 | 98.93c | 98.79% | -0.13 pts | -0.33 a +0.07 | 48 |
| clima_cierre | tocadas | 3773 | 31 | 98.96c | 98.73% | -0.23 pts | -0.45 a -0.01 | 48 |
| cripto_cierre | todas | 2135 | 134 | 98.67c | 99.06% | +0.39 pts | -0.25 a +1.03 | 20 |
| cripto_cierre | tocadas | 1931 | 116 | 98.77c | 98.96% | +0.19 pts | -0.52 a +0.90 | 20 |
| deportes_previo | todas | 6810 | 244 | 97.90c | 97.28% | -0.61 pts | -1.13 a -0.10 | 189 |
| deportes_previo | tocadas | 6634 | 241 | 97.93c | 97.27% | -0.65 pts | -1.17 a -0.14 | 185 |
| otros_cierre | todas | 1465 | 50 | 99.14c | 98.70% | -0.44 pts | -1.45 a +0.57 | 19 |
| otros_cierre | tocadas | 1388 | 49 | 99.13c | 98.63% | -0.49 pts | -1.54 a +0.55 | 19 |
| post_fin_90_97 | todas | 57 | 18 | 94.01c | 96.49% | +2.48 pts | -2.09 a +7.06 | 2 |
| post_fin_90_97 | tocadas | 53 | 15 | 94.05c | 96.23% | +2.18 pts | -2.74 a +7.09 | 2 |
| TOTAL | todas | 14440 | 461 | 98.40c | 98.10% | -0.30 pts | -0.59 a -0.01 | 278 |
| TOTAL | tocadas | 13779 | 437 | 98.43c | 98.04% | -0.39 pts | -0.69 a -0.09 | 274 |

Peores casos del registro sombra:

- 99.8c -> pago 0.0 | deportes_previo | Spread: Grizzlies (-32.5)
- 99.8c -> pago 0.0 | deportes_previo | Khor Fakkan Club vs. Ajman Club: O/U 7.5
- 99.8c -> pago 0.0 | deportes_previo | ZED FC vs. Montakhab Suez Petrojet: O/U 6.5
- 99.8c -> pago 0.0 | otros_cierre | Will Google (GOOGL) close above $275 on December 17?
- 99.8c -> pago 0.0 | clima_cierre | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.7c -> pago 0.0 | deportes_previo | Games Total: O/U 4.5
- 99.5c -> pago 0.0 | clima_cierre | Will the highest temperature in Tel Aviv be 14°C on December 16?
- 99.5c -> pago 0.0 | deportes_previo | Games Total: O/U 2.5
- 99.4c -> pago 0.0 | deportes_previo | GKS Katowice vs. Wisla Krakow: O/U 7.5
- 99.4c -> pago 0.0 | otros_cierre | Will NVIDIA (NVDA) close at $140-$145 on the final day of trading of the week of Dec 14 – 

## Veredicto

No concluyente: este mes se simulo con el punto medio, no con ventas reales, y no hay recalculo.
