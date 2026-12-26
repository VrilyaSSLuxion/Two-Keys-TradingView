# Two Keys + Exit Alert – TradingView (Pine Script v6)

Geänderte Fassung des Indikators **„Two Keys“ von [Power of Trading](https://poweroftrading.app)**. Neu ist vor allem, dass ein einziger Alarm jetzt **Einstieg und Ausstieg** meldet. Idee und Signalregeln stammen vom Original.

![Two Keys + Exit Alert auf Gold, 1 Stunde](bilder/vorschau.png)

| | |
|---|---|
| 🎬 Video zur Strategie | [Power of Trading auf YouTube](https://www.youtube.com/watch?v=Q7JtRrCbAPc) |
| 🌐 Original-Webseite | [poweroftrading.app](https://poweroftrading.app/#keys) |
| 📈 Meine Webseite | [Strategien](https://vrilyassluxion.github.io/strategien/) · [Indikatoren](https://vrilyassluxion.github.io/indikatoren/) |

> Keine Anlageberatung. Alle Ergebnisse sind Rückrechnungen und sagen nichts über die Zukunft aus.

## Die Strategie

1. **Schlüssel 1, die Linie:** Sie folgt dem Kurs im Abstand von 3,5 ATR und dreht, wenn eine Kerze jenseits der Linie schließt.
2. **Schlüssel 2, der Bruch:** Eine Kerze schließt über dem letzten Schwung-Hoch oder unter dem letzten Schwung-Tief (BOS / CHoCH).
3. **Einstieg:** nur, wenn beide in dieselbe Richtung zeigen. Nach dem Drehen der Linie wartet das Skript höchstens 24 Kerzen auf den Bruch.
4. **Ausstieg:** wenn die Linie wieder dreht („Trade over, the line turned“).

## Was gegenüber dem Original neu ist

- „Beliebiger alert()-Funktionsaufruf“ meldet auch das **Ende eines Trades**, mit Einstieg, Ausstieg und Ergebnis in R. Im Original meldet er nur Einstiege.
- Endet ein Trade und kommt auf derselben Kerze das Gegensignal, steht beides in einer Meldung.
- Das Ergebnis in R steht im Chart, wo der Trade endete.
- Zuschaltbare Vorwarnung, wenn erst die Linie gedreht hat.

Die Regeln für Linie, Bruch und Signal sind unverändert.

## Dateien

| Datei | Was |
|---|---|
| [`Two_Keys_Exit_Alert.pine`](Two_Keys_Exit_Alert.pine) | der Indikator |
| [`original/Two_Keys_Original.pine`](original/Two_Keys_Original.pine) | unverändertes Original zum Vergleich |
| [`backtest/`](backtest/) | Nachbau der Regeln in Python und die [Ergebnisse](backtest/ERGEBNISSE.md) |

Eine `strategy()`-Fassung für den Strategietester gibt es noch nicht.

## Einrichten

1. TradingView → **Pine Editor** → Inhalt von `Two_Keys_Exit_Alert.pine` einfügen → **Speichern** → **Zum Chart hinzufügen**.
2. Getestet ist die Regel auf **Gold (XAUUSD), 1 Stunde**.
3. **Alarm erstellen** → Bedingung „2Keys Exit“ → „Beliebiger alert()-Funktionsaufruf“.

Das Skript kompiliert in TradingView ohne Fehler. Eine echte Alarmmeldung wurde noch nicht geprüft.

## Backtest in Kürze

Gold, 1 Stunde, Mai 2020 bis 24.12.2026, 0,25 $ Kosten je Unze und Trade:

| | |
|---|---|
| Trades | 788 |
| Gewinner | 39,3 % |
| Profitfaktor | 1,21 |
| 10.000 $ wurden zu | 15.403 $ |
| Gold einfach halten | 21.623 $ |
| Größter Rückgang | 23,2 % |

**Gold einfach zu halten brachte mehr.** Ohne die zehn besten Trades wäre das Ergebnis ein Verlust, und Short allein verlor Geld. Alle Zahlen stehen unter [Ergebnisse](backtest/ERGEBNISSE.md).

## Gut zu wissen

- Signale entstehen nur auf geschlossenen Kerzen und werden später nicht verschoben. „LONG ?“ und „SHORT ?“ gehören zur offenen Kerze und können wieder verschwinden.
- Der Ausstieg braucht einen Schlusskurs jenseits der Linie. Ein Verlust kann deshalb größer als 1 R werden.
- Ein Bruch, der vor dem Drehen der Linie passiert ist, zählt sofort, auch wenn er alt ist.

## Lizenz und Quelle

Original: „Two Keys“, © Power of Trading, [Mozilla Public License 2.0](LICENSE). Diese geänderte Fassung steht unter derselben Lizenz. Keine Verbindung zu Power of Trading oder TradingView.
