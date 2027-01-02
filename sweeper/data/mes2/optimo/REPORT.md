# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 22.5 de 28 | corridas: 584
- Dias efectivos (con datos para ver llenados): 17.8 de 22.5
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 348 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 192 corridas
- Capital inicial: $1,000.00 | valor actual: $978.57 | P&L: $-21.43 (-2.14%)
- Efectivo libre: $199.38 | en ordenes abiertas: $538.15 (13) | en posiciones: $241.11 (5)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 885 colocadas, 147 llenadas, 326 tocadas sin llenarse (sorteo 30%), 399 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 31 | 98.90c | 96.65% | 83.8-99.4% | -2.26 pts | $-34.98 | 0.95 |
| cripto_cierre | 41 | 99.02c | 97.39% | 87.4-99.6% | -1.63 pts | $-32.54 | 0.18 |
| deportes_ganador | 43 | 98.21c | 100.00% | 91.8-100.0% | +1.79 pts | $+35.41 | 0.57 |
| otros_cierre | 27 | 99.18c | 100.00% | 87.5-100.0% | +0.82 pts | $+10.74 | 0.79 |
| TOTAL | 142 | 98.79c | 98.48% | 95.0-99.6% | -0.30 pts | $-21.36 | 0.58 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |
| $-50.36 | 97.4c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.33 | 99.6c | 99.8c | otros_cierre |  | Will "The Angry Birds Movie 3" 5-Day Opening Weekend Box Office be between 10m a |
| $44.42 | 98.8c | 98.8c | otros_cierre |  | Will Billie Eilish have a #1 song on the Billboard Hot 100 in 2026? |
| $48.56 | 99.0c | 98.5c | clima_cierre |  | Will a hurricane make landfall in Hawaii before 2027? |
| $48.87 | 99.7c | 99.8c | clima_cierre |  | Will the lowest 2026 Great Salt Lake elevation be 4,189.3 or 4,189.4 ft? |
| $48.93 | 99.7c | 99.8c | clima_cierre |  | Will it rain in Dallas, TX on January 1? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 12474 | sin dato: 0 | abiertas: 701 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 5192 | 57 | 99.03c | 99.27% | +0.24 pts | +0.02 a +0.47 | 38 |
| clima_cierre | tocadas | 2891 | 55 | 98.79c | 98.82% | +0.04 pts | -0.34 a +0.41 | 34 |
| cripto_cierre | todas | 3995 | 253 | 98.89c | 99.52% | +0.63 pts | +0.29 a +0.97 | 19 |
| cripto_cierre | tocadas | 2444 | 173 | 98.69c | 99.22% | +0.53 pts | -0.03 a +1.09 | 19 |
| deportes_ganador | todas | 566 | 173 | 98.60c | 99.65% | +1.05 pts | +0.53 a +1.56 | 2 |
| deportes_ganador | tocadas | 371 | 153 | 98.37c | 99.73% | +1.36 pts | +0.81 a +1.91 | 1 |
| otros_cierre | todas | 2721 | 88 | 99.03c | 99.74% | +0.71 pts | +0.23 a +1.20 | 7 |
| otros_cierre | tocadas | 1473 | 83 | 98.75c | 99.59% | +0.85 pts | +0.18 a +1.52 | 6 |
| TOTAL | todas | 12474 | 571 | 98.96c | 99.47% | +0.51 pts | +0.33 a +0.68 | 66 |
| TOTAL | tocadas | 7179 | 464 | 98.73c | 99.16% | +0.44 pts | +0.15 a +0.72 | 60 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.3c -> pago 0.0 | clima_cierre | Will the highest temperature in Madrid be 18°C or higher on December 29?
- 99.3c -> pago 0.0 | clima_cierre | Will the highest temperature in New York City be between 48°F and 49°F on December 31?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Shanghai be 9°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 17°C on December 29?
- 99.1c -> pago 0.0 | clima_cierre | Will the highest temperature in Paris be 11°C on December 25?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 11°C on December 21?

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: -0.64 pts (IC95 -1.37 a +0.09; n=1571, 795 eventos, 32 perdidas)
- Conservadora: -0.76 pts (IC95 -1.55 a +0.03; n=1454, 752 eventos, 32 perdidas)
