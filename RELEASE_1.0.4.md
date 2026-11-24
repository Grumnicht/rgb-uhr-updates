# RGB-Wanduhr Update 1.0.4

Fünf unabhängig konfigurierbare WhatsApp-Kontakte mit eigenen, **lokal in Home Assistant gespeicherten** Kontakt-IDs, Farb-/Helligkeitsreglern und Blinkdauer (0 = 10 Sekunden, 1–120 Sekunden wählbar). Die letzte Nachricht übernimmt die Anzeige.

## Installation

Im RGB-Uhr Update-Manager erst **Prüfen**, dann **Installieren**. Anschließend HA-Konfiguration prüfen und Home Assistant neu starten. Der Wemos muss nicht neu geflasht werden.

**Dashboard:** Die bisherige RGB-Wanduhr-Seite ist noch nicht updateverwaltet. Deshalb die alte WhatsApp-Karte einmalig manuell löschen und den Inhalt von [dashboard_whatsapp_mehrere_kontakte.yaml](dashboard_whatsapp_mehrere_kontakte.yaml) als **eine** manuelle Karte hinzufügen. Bei Bedarf auch die Karte 'LED-Rohdaten (Diagnose)' manuell entfernen. Die LED-Sensoren bleiben im Hintergrund erhalten.

**Privatsphäre:** Das öffentliche Repository enthält keine Kontakt-IDs. Die Felder sind mit `mode: password` maskiert, aber in Home Assistant selbst nicht verschlüsselt. Keine privaten `state.json`-Dateien/Backups veröffentlichen.

**Hinweis:** Eine separat angelegte alte WhatsApp-Automation für einen einzelnen Kontakt muss gegebenenfalls deaktiviert werden, damit nicht mehrere Automationen blinken. Lokaler Funktionstest empfohlen, weil noch keine Integration auf der HA-Instanz des Nutzers geprüft wurde.
