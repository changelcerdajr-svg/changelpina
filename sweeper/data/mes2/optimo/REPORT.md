# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 5.7 de 28 | corridas: 123
- Capital inicial: $1,000.00 | valor actual: $1,004.66 | P&L: $+4.66 (+0.47%)
- Efectivo libre: $206.04 | en ordenes abiertas: $349.40 (7) | en posiciones: $449.58 (9)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 194 colocadas, 19 llenadas, 25 tocadas sin llenarse (sorteo 30%), 143 expiradas

## Operaciones cerradas: pago real contra precio pagado

| Regla | n | Precio medio | Pago real | IC95 del pago | Edge | P&L | Dias medios |
|---|---|---|---|---|---|---|---|
| cripto_cierre | 3 | 99.27c | 100.00% | 43.8-100.0% | +0.73 pts | $+1.11 | 0.15 |
| deportes_ganador | 3 | 99.13c | 100.00% | 43.8-100.0% | +0.87 pts | $+1.32 | 0.26 |
| otros_cierre | 4 | 98.73c | 100.00% | 51.0-100.0% | +1.27 pts | $+2.59 | 0.14 |
| TOTAL | 10 | 99.01c | 100.00% | 72.2-100.0% | +0.99 pts | $+5.02 | 0.18 |

## Peores casos

| P&L | Precio | Pago | Regla | Mercado |
|---|---|---|---|---|

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.18 | 99.7c | 98.2c | otros_cierre |  | Military action against Crimean Bridge by December 15? |
| $50.22 | 97.5c | 99.7c | clima_cierre |  | Will the highest temperature in Warsaw be 8°C on December 16? |
| $49.95 | 99.6c | 99.6c | otros_cierre |  | Will the US national average gas price be between $3.3800 and $3.3899 on Decembe |
| $50.19 | 97.1c | 95.3c | cripto_cierre |  | Will the price of Bitcoin be less than $42,000 on December 16? |
| $50.19 | 99.7c | 100.0c | cripto_cierre |  | Will the price of Ethereum be above $1,100 on December 16? |
| $50.22 | 97.2c | 97.2c | deportes_ganador |  | North Florida Ospreys vs. Texas Tech Red Raiders (W) |
| $50.18 | 97.7c | 97.4c | deportes_ganador |  | Will SBV Vitesse win on 2026-12-16? |
| $50.19 | 98.2c | 98.2c | deportes_ganador |  | Will Oud-Heverlee Leuven Women win on 2026-12-16? |
| $48.26 | 97.4c | 97.8c | deportes_ganador |  | Will FK Austria Wien win on 2026-12-16? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 2179 | abiertas: 471 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 960 | 98.91c | 99.38% | +0.46 pts | -0.03 a +0.96 | 6 |
| clima_cierre | tocadas | 500 | 98.64c | 98.80% | +0.16 pts | -0.79 a +1.11 | 6 |
| cripto_cierre | todas | 849 | 98.84c | 100.00% | +1.16 pts | +1.10 a +1.21 | 0 |
| cripto_cierre | tocadas | 648 | 98.75c | 100.00% | +1.25 pts | +1.19 a +1.32 | 0 |
| deportes_ganador | todas | 122 | 98.53c | 99.18% | +0.65 pts | -0.95 a +2.24 | 1 |
| deportes_ganador | tocadas | 79 | 98.36c | 100.00% | +1.64 pts | +1.48 a +1.80 | 0 |
| otros_cierre | todas | 248 | 98.93c | 100.00% | +1.07 pts | +1.00 a +1.14 | 0 |
| otros_cierre | tocadas | 151 | 98.70c | 100.00% | +1.30 pts | +1.22 a +1.39 | 0 |
| TOTAL | todas | 2179 | 98.87c | 99.68% | +0.81 pts | +0.58 a +1.05 | 7 |
| TOTAL | tocadas | 1378 | 98.68c | 99.56% | +0.88 pts | +0.54 a +1.23 | 6 |

Peores casos del registro sombra:

- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.4c -> pago 0.0 | deportes_ganador | no tocada | Tarleton State Texans vs. Texas A&M Aggies (W)
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?

## Veredicto

Aun no hay veredicto: van 10 operaciones cerradas en 5.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
