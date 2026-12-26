# Backtest „Two Keys“ – Ergebnisse

Die Regeln wurden in Python nachgebaut. Gerechnet wird von Schlusskurs zu Schlusskurs. Das ist kein Lauf des TradingView-Strategietesters.

- **Markt:** XAUUSD, 1 Stunde, Daten aus MetaTrader (40.000 Kerzen, 13.03.2020 bis 24.12.2026)
- **Auswertung:** Trades ab Mai 2020, 0,25 $ Kosten je Unze und Trade
- **Konto:** 10.000 $, jeder Trade mit dem ganzen Konto ohne Hebel
- **Zeitraum halten:** aus 10.000 $ wären 21.623 $ geworden

## Überblick

| Variante | Trades | Gewinner | Profitfaktor | 10.000 $ → | Größter Rückgang |
|---|---:|---:|---:|---:|---:|
| **Two Keys** | 788 | 39,3 % | 1,21 | 15.403 $ | 23,2 % |
| nur Long | 381 | 44,6 % | 1,42 | 18.751 $ | 14,5 % |
| nur Short | 407 | 34,4 % | 1,02 | 8.215 $ | 41,4 % |
| nur die Linie, ohne Bruch | 1.292 | 37,5 % | 1,07 | 12.906 $ | 24,8 % |
| fester Stop auf der Linie | 788 | 37,6 % | 1,17 | 13.915 $ | 24,5 % |
| ohne die 10 besten Trades | 778 | 38,6 % | 0,98 | 8.887 $ | 33,2 % |

## Nach Jahren

| Jahr | Trades | Gewinner | Profitfaktor | 10.000 $ → |
|---|---:|---:|---:|---:|
| 2020 (ab Mai) | 70 | 37,1 % | 1,37 | 10.888 $ |
| 2021 | 135 | 31,9 % | 0,72 | 8.526 $ |
| 2022 | 117 | 36,8 % | 1,02 | 10.047 $ |
| 2023 | 119 | 44,5 % | 1,31 | 11.115 $ |
| 2024 | 125 | 39,2 % | 1,21 | 10.705 $ |
| 2025 | 116 | 42,2 % | 1,19 | 11.205 $ |
| 2026 | 106 | 44,3 % | 1,39 | 12.388 $ |

## Kosten

| Kosten je Unze und Trade | Profitfaktor | 10.000 $ → |
|---|---:|---:|
| 0,00 $ | 1,23 | 16.820 $ |
| 0,25 $ | 1,21 | 15.403 $ |
| 0,50 $ | 1,18 | 14.106 $ |
| 1,00 $ | 1,13 | 11.830 $ |

## Einordnung

- Der Vorteil ist statistisch nicht gesichert (t-Wert etwa 1,4 bis 1,6).
- Die längste Verlustserie hatte 13 Trades, der schlechteste Trade verlor 3,17 R.
- 84 der 478 Verlierer verloren mehr als 1,05 R, weil der Ausstieg erst zum Schlusskurs kommt.
- Bei 299 von 797 Signalen war der Bruch schon älter als 24 Kerzen.
- **Probe auf nachträgliche Änderungen:** Mit abgeschnittener Historie entstehen dieselben 596 Trades.

Der Autor nennt auf seiner Seite 740 Trades, 39 % Gewinner und 16.212 $ bis September 2026. Zeitraum, Kursquelle und Kosten unterscheiden sich, das Bild ist ähnlich.

## Selbst rechnen

```
python backtest.py daten.json
python robust.py daten.json
```

Die Kursdaten liegen wegen der Rechte des Brokers nicht bei. Erwartet wird eine JSON-Datei mit dem Feld `result`, darin CSV-Text mit den Spalten `time,open,high,low,close`. Die vollständige Ausgabe steht in [`ausgabe.txt`](ausgabe.txt).
