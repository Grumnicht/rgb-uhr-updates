# RGB-Wanduhr 1.0.7 – Countdown und Stoppuhr (Vorabstand)

**Status: Vorabstand; nicht installierbares OTA-Release.**

Geplante Funktionen:

- Countdown mit einstellbarer Dauer (1–99 Minuten), Start/Pause/Fortsetzen/Reset.
- Countdown-Einblendung in frei einstellbaren Intervallen und für einstellbare Dauer.
- Stoppuhr mit Start/Pause/Fortsetzen/Reset und Anzeige als `MM:SS`.
- **Nur die laufende Stoppuhr** hat dauerhaft höchste Priorität. Pausierte Stoppuhr gibt die Anzeige frei.
- Bei laufender Stoppuhr tritt der Countdown als Anzeige zurück, zählt aber weiter.
- Bedienung über Home Assistant.

## Noch offen

Die bisherige Anzeige-Engine `/config/custom_templates/rgb_uhr.jinja` und `/config/packages/rgb_uhr.yaml` müssen mit `sensor.rgb_uhr_timer_anzeige` verbunden werden, damit die vier Uhrziffern tatsächlich `MM:SS` anzeigen. Der Entwurf enthält nur separate Home-Assistant-Steuerung und eine Dashboard-Vorlage; eine Integration in die vorhandene 1.0.6-LED-Ausgabe ist noch nicht geprüft.

Der vorbereitete Entwurf wurde im Chat als `RGB_Wanduhr_Timer_Stoppuhr_1.0.7_Entwurf.zip` bereitgestellt. Dieses Archiv ist **nicht** das von Home Assistant erwartete `rgb_uhr_update.zip`.

**Wichtig:** `manifest.json` bleibt auf `1.0.6`, und die bestehende OTA-Datei darf nicht durch den Entwurf ersetzt werden. Vor einer tatsächlichen Freigabe müssen die Live-Dateien mit dem Timer-Code zusammengeführt, Anzeige und HA-Konfiguration geprüft und ein vollständiges OTA-Archiv mit SHA-256 erstellt werden.
