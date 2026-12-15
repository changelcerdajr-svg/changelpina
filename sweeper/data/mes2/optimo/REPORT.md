# Sweeper de Polymarket: reporte del simulador de papel (perfil optimo)

Dinero virtual. Ninguna orden real. Se regenera en cada corrida.

- Inicio: 2026-12-11T00:16:26Z | dias corridos: 4.7 de 28 | corridas: 99
- Capital inicial: $1,000.00 | valor actual: $1,000.00 | P&L: $+0.00 (+0.00%)
- Efectivo libre: $200.00 | en ordenes abiertas: $700.00 (14) | en posiciones: $100.00 (2)
- Capital inmovilizado (mercado abierto > 7 dias tras su fecha de fin): $0.00 en 0 posiciones
- Ordenes virtuales: 158 colocadas, 2 llenadas, 8 tocadas sin llenarse (sorteo 30%), 134 expiradas

## Operaciones cerradas: pago real contra precio pagado

Todavia no hay operaciones cerradas.

## Posiciones abiertas

| Costo | Precio | Marca | Regla | Inmovilizada | Mercado |
|---|---|---|---|---|---|
| $50.00 | 98.2c | 98.2c | otros_cierre |  | Will Joe Henley come in third-place on The Voice season 30? |
| $50.00 | 99.5c | 99.5c | cripto_cierre |  | Will Bitcoin reach $48,000 on December 14? |

## Registro sombra: todas las oportunidades detectadas, sin limite de capital

Cada mercado que cumple una regla se anota una vez al precio limite que se habria puesto. "Tocadas" son las que el precio alcanzo en las 12h siguientes (las unicas que un maker podria llenar).

- Resueltas: 1753 | abiertas: 373 | abiertas mas de 7 dias despues de su fecha de fin: 0

| Regla | Grupo | n | Precio medio | Pago real | Edge | IC95 del edge | Perdidas |
|---|---|---|---|---|---|---|---|
| clima_cierre | todas | 763 | 98.89c | 99.21% | +0.32 pts | -0.30 a +0.95 | 6 |
| clima_cierre | tocadas | 400 | 98.63c | 98.50% | -0.13 pts | -1.32 a +1.06 | 6 |
| cripto_cierre | todas | 710 | 98.84c | 100.00% | +1.16 pts | +1.10 a +1.22 | 0 |
| cripto_cierre | tocadas | 555 | 98.73c | 100.00% | +1.27 pts | +1.21 a +1.34 | 0 |
| deportes_ganador | todas | 94 | 98.52c | 100.00% | +1.48 pts | +1.33 a +1.64 | 0 |
| deportes_ganador | tocadas | 57 | 98.30c | 100.00% | +1.70 pts | +1.50 a +1.90 | 0 |
| otros_cierre | todas | 186 | 98.89c | 100.00% | +1.11 pts | +1.03 a +1.19 | 0 |
| otros_cierre | tocadas | 118 | 98.69c | 100.00% | +1.31 pts | +1.21 a +1.40 | 0 |
| TOTAL | todas | 1753 | 98.85c | 99.66% | +0.81 pts | +0.53 a +1.08 | 6 |
| TOTAL | tocadas | 1130 | 98.67c | 99.47% | +0.80 pts | +0.38 a +1.23 | 6 |

Peores casos del registro sombra:

- 98.7c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Lucknow be 19°C on December 14?
- 98.5c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 24°C on December 12?
- 98.4c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Karachi be 28°C on December 11?
- 98.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wellington be 23°C on December 12?
- 97.6c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Wuhan be 4°C on December 14?
- 97.1c -> pago 0.0 | clima_cierre | tocada | Will the highest temperature in Toronto be 12°C on December 13?

## Veredicto

Aun no hay veredicto: van 0 operaciones cerradas en 4.7 dias. El plan pide 4 semanas de papel y aqui se exigen al menos 100 operaciones cerradas antes de concluir.
