# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 18.9 de 28 | corridas: 487
- Dias efectivos (con datos para ver llenados): 14.3 de 18.9
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 126 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 95 corridas
- Capital inicial: $1,000.00 | valor actual: $961.77 | P&L: $-38.23 (-3.82%)
- Efectivo libre: $195.05 | en ordenes abiertas: $284.01 (8) | en posiciones: $483.35 (11)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 756 colocadas, 124 llenadas, 284 tocadas sin llenarse (sorteo 30%), 340 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 24 | 98.87c | 95.69% | 79.8-99.3% | -3.17 pts | $-38.29 | 0.89 |
| cripto_cierre | 34 | 99.05c | 96.93% | 85.1-99.5% | -2.12 pts | $-35.84 | 0.19 |
| deportes_ganador | 29 | 98.20c | 100.00% | 88.3-100.0% | +1.80 pts | $+26.47 | 0.51 |
| otros_cierre | 26 | 99.20c | 100.00% | 87.1-100.0% | +0.80 pts | $+10.08 | 0.65 |
| TOTAL | 113 | 98.82c | 98.16% | 93.8-99.5% | -0.66 pts | $-37.59 | 0.53 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|
| $-50.73 | 97.8c | 0.0 | clima_cierre | Carolina Hurricanes vs. Utah: O/U 2.5 |
| $-50.36 | 97.4c | 0.0 | cripto_cierre | Solana Up or Down - December 27, 12:00PM-4:00PM ET |

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.33 | 99.6c | 97.8c | otros_cierre |  | Will "The Angry Birds Movie 3" 5-Day Opening Weekend Box Office be between 10m a |
| $50.32 | 98.7c | 99.5c | otros_cierre |  | Will the next Grok model (4.8+) be released on December 27, 2026? |
| $46.90 | 99.3c | 99.6c | clima_cierre |  | Will the highest temperature in London be 10°C on December 29? |
| $41.35 | 98.0c | 97.7c | deportes_ganador |  | Houston Christian Huskies vs. Oklahoma State Cowboys |
| $48.08 | 98.9c | 98.9c | deportes_ganador |  | Spartanburg Methodist Pioneers vs. UNC Asheville Bulldogs |
| $5.99 | 98.4c | 99.2c | deportes_ganador |  | South Carolina State Bulldogs vs. South Carolina Gamecocks |
| $48.06 | 98.5c | 98.5c | deportes_ganador |  | Samford Bulldogs vs. Alabama Crimson Tide |
| $48.07 | 99.5c | 99.5c | cripto_cierre |  | Will Bitcoin reach $51,000 on December 29? |
| $48.08 | 99.3c | 98.5c | clima_cierre |  | Will the highest temperature in London be 10°C on December 30? |
| $48.08 | 99.3c | 99.3c | clima_cierre |  | Will the highest temperature in London be 13°C on December 30? |
| $48.08 | 97.0c | 97.5c | deportes_ganador |  | Toledo Rockets vs. Michigan Wolverines |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 8475 | sin dato: 0 | abiertas: 581 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 4330 | 49 | 99.03c | 99.28% | +0.26 pts | +0.01 a +0.50 | 31 |
| clima_cierre | tocadas | 2379 | 47 | 98.78c | 98.82% | +0.04 pts | -0.37 a +0.46 | 28 |
| cripto_cierre | todas | 2884 | 200 | 98.80c | 99.62% | +0.82 pts | +0.49 a +1.15 | 11 |
| cripto_cierre | tocadas | 2002 | 138 | 98.68c | 99.45% | +0.77 pts | +0.29 a +1.26 | 11 |
| deportes_ganador | todas | 393 | 145 | 98.43c | 99.49% | +1.06 pts | +0.36 a +1.77 | 2 |
| deportes_ganador | tocadas | 283 | 126 | 98.27c | 99.65% | +1.37 pts | +0.67 a +2.08 | 1 |
| otros_cierre | todas | 868 | 67 | 98.89c | 100.00% | +1.11 pts | +0.99 a +1.24 | 0 |
| otros_cierre | tocadas | 589 | 62 | 98.70c | 100.00% | +1.30 pts | +1.20 a +1.40 | 0 |
| TOTAL | todas | 8475 | 461 | 98.91c | 99.48% | +0.57 pts | +0.39 a +0.76 | 44 |
| TOTAL | tocadas | 5253 | 373 | 98.70c | 99.24% | +0.53 pts | +0.25 a +0.82 | 40 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Shanghai be 9°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 17°C on December 29?
- 99.1c -> pago 0.0 | clima_cierre | Will the highest temperature in Paris be 11°C on December 25?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in New York City be between 52°F and 53°F on December 25?
- 98.8c -> pago 0.0 | cripto_cierre | Will XRP reach $0.80 on December 22?

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: -0.64 pts (IC95 -1.37 a +0.09; n=1571, 795 eventos, 32 perdidas)
- Conservadora: -0.76 pts (IC95 -1.55 a +0.03; n=1454, 752 eventos, 32 perdidas)
