# RGB-Wanduhr 1.0.5 – Dashboard-Updates über GitHub

Diese Version aktualisiert die Datei `/config/rgb_uhr_dashboard.yaml`. Sie ändert keine Uhrlogik, keine WhatsApp-IDs und keine ESPHome-Firmware.

**Einmalige Voraussetzung vor Installation über den Update-Button:**
1. Die Uhrfunktionen von Version **1.0.4** sollten installiert sein.
2. Home Assistant muss ein **neues YAML-Dashboard** kennen:

```yaml
lovelace:
  dashboards:
    rgb-uhr-auto:
      mode: yaml
      filename: rgb_uhr_dashboard.yaml
      title: RGB-Wanduhr Auto
      icon: mdi:clock-digital
      show_in_sidebar: true
```

Wenn in `configuration.yaml` schon ein `lovelace:`-Schlüssel vorhanden ist, nur den `dashboards:`-Eintrag darin ergänzen, keinen zweiten `lovelace:`-Block anlegen. Alte Benutzer-Dashboards bleiben unverändert.

3. Die mitgelieferte Startdatei `rgb_uhr_dashboard.yaml` aus dem einmaligen Einrichtungs-ZIP nach `/config/` kopieren.
4. In `/config/rgb_uhr_updater/config.json` **nur** `"managed_dashboard": true` einstellen; Version und GitHub-URL nicht ändern.
5. HA-Konfiguration prüfen und neustarten. In der Seitenleiste erscheint `RGB-Wanduhr Auto`; dort unter `Updates` Version 1.0.5 installieren.

Ab dann werden **neue Dashboard-Karten und Uhrkonfigurationen**, soweit im Update-ZIP enthalten, beim Knopfdruck mitgesichert und aktualisiert. Das bisherige in HA direkt erstellte Dashboard wird bewusst **nicht** überschrieben. Es kann nach erfolgreichem Test aus der Seitenleiste ausgeblendet werden.

Das neue Dashboard besitzt die Ansichten **Steuerung**, **WhatsApp (5 Kontakte)** und **Updates**, inklusive Stromverbrauch und ohne Rohdaten-Karte. Kontakt-IDs bleiben lokal in Home Assistant. Bei Updates werden lokale Änderungen an `/config/rgb_uhr_dashboard.yaml` überschrieben.

Weitere Einrichtungshinweise sind im Einrichtungs-ZIP enthalten, das im Chat bereitgestellt wurde.