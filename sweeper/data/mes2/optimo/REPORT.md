# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 18.4 de 28 | corridas: 471
- Dias efectivos (con datos para ver llenados): 13.7 de 18.4
  - Sin datos del 2026-12-10 19:02 al 2026-12-15 15:58 UTC: Polymarket retiro el historial de precios que usaba el simulador (HTTP 410).
- Categorias corregidas y escaner completo desde: 2026-12-26T12:51:36Z
- Escaner: 92 ventanas llegaron al tope de Gamma, 0 quedaron cortadas y 0 pedidos fallaron, en 79 corridas
- Capital inicial: $1,000.00 | valor actual: $960.90 | P&L: $-39.10 (-3.91%)
- Efectivo libre: $198.80 | en ordenes abiertas: $520.41 (13) | en posiciones: $242.19 (6)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 728 colocadas, 117 llenadas, 272 tocadas sin llenarse (sorteo 30%), 326 expiradas, 0 sin dato

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| clima_cierre | 24 | 98.87c | 95.69% | 79.8-99.3% | -3.17 pts | $-38.29 | 0.89 |
| cripto_cierre | 32 | 99.05c | 96.74% | 84.3-99.4% | -2.31 pts | $-36.85 | 0.20 |
| deportes_ganador | 29 | 98.20c | 100.00% | 88.3-100.0% | +1.80 pts | $+26.47 | 0.51 |
| otros_cierre | 26 | 99.20c | 100.00% | 87.1-100.0% | +0.80 pts | $+10.08 | 0.65 |
| TOTAL | 111 | 98.82c | 98.13% | 93.7-99.5% | -0.69 pts | $-38.60 | 0.54 |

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
| $47.30 | 98.5c | 98.5c | cripto_cierre |  | Solana Up or Down - December 29, 12:00AM-4:00AM ET |
| $46.90 | 99.3c | 99.6c | clima_cierre |  | Will the highest temperature in London be 10°C on December 29? |
| $41.35 | 98.0c | 97.7c | deportes_ganador |  | Houston Christian Huskies vs. Oklahoma State Cowboys |
| $5.99 | 98.4c | 98.5c | deportes_ganador |  | South Carolina State Bulldogs vs. South Carolina Gamecocks |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

- Resueltas: 8239 | sin dato: 0 | abiertas: 473 | abiertas mas de 7 dias despues de su fecha de fin: 2
- "Tocadas" significa que el PUNTO MEDIO bajo del limite. No es una venta: exagera lo que se podia comprar.
- El IC95 agrupa los mercados del mismo evento (aqui, por categoria y hora de cierre: estas filas no guardaron el evento).

| Regla | Grupo | n | Eventos | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 4203 | 47 | 99.02c | 99.29% | +0.26 pts | +0.01 a +0.51 | 30 |
| clima_cierre | tocadas | 2312 | 45 | 98.78c | 98.79% | +0.01 pts | -0.42 a +0.43 | 28 |
| cripto_cierre | todas | 2790 | 191 | 98.80c | 99.61% | +0.81 pts | +0.47 a +1.15 | 11 |
| cripto_cierre | tocadas | 1958 | 134 | 98.67c | 99.44% | +0.77 pts | +0.28 a +1.26 | 11 |
| deportes_ganador | todas | 390 | 143 | 98.43c | 99.49% | +1.06 pts | +0.35 a +1.77 | 2 |
| deportes_ganador | tocadas | 282 | 125 | 98.27c | 99.65% | +1.37 pts | +0.67 a +2.08 | 1 |
| otros_cierre | todas | 856 | 65 | 98.89c | 100.00% | +1.11 pts | +0.98 a +1.24 | 0 |
| otros_cierre | tocadas | 580 | 60 | 98.71c | 100.00% | +1.29 pts | +1.19 a +1.39 | 0 |
| TOTAL | todas | 8239 | 446 | 98.90c | 99.48% | +0.57 pts | +0.38 a +0.77 | 43 |
| TOTAL | tocadas | 5132 | 364 | 98.70c | 99.22% | +0.52 pts | +0.23 a +0.81 | 40 |

Peores casos del registro sombra:

- 99.7c -> pago 0.0 | clima_cierre | Will the highest temperature in Miami be between 70°F and 71°F on December 20?
- 99.5c -> pago 0.0 | cripto_cierre | Solana Up or Down - December 17, 5:00PM-5:05PM ET
- 99.4c -> pago 0.0 | clima_cierre | Will the highest temperature in Lucknow be 17°C on December 17?
- 99.2c -> pago 0.0 | clima_cierre | Will the highest temperature in Shanghai be 9°C on December 17?
- 99.1c -> pago 0.0 | clima_cierre | Will the highest temperature in Paris be 11°C on December 25?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 10°C on December 20?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in Guangzhou be 11°C on December 21?
- 98.9c -> pago 0.0 | clima_cierre | Will the highest temperature in New York City be between 52°F and 53°F on December 25?
- 98.8c -> pago 0.0 | cripto_cierre | Will XRP reach $0.80 on December 22?
- 98.7c -> pago 0.0 | clima_cierre | Will the highest temperature in Lucknow be 19°C on December 14?

## Veredicto

**No concluyente**, segun el recalculo con ventas reales del 2026-12-26 (data/recalculo/). La cartera de arriba uso el modelo viejo de llenado y no cuenta.

- Optimista: -0.64 pts (IC95 -1.37 a +0.09; n=1571, 795 eventos, 32 perdidas)
- Conservadora: -0.76 pts (IC95 -1.55 a +0.03; n=1454, 752 eventos, 32 perdidas)
