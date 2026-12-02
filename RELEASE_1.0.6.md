# RGB-Wanduhr 1.0.6 – Einstellungen nach Neustart behalten

Behebt feste YAML-Startwerte: 28 dauerhafte Helfer nutzen nun die native HA-Zustandswiederherstellung statt `initial`. IDs und vorhandene WhatsApp-Kontakte bleiben unveraendert. Test-/Einzelsteuerungs- und interne Meldungszustaende behalten ihre bisherigen sicheren Startwerte. Der Betriebsmodus (einschliesslich Aus) wird wiederhergestellt.

## Installation

Fuer bestehende Installationen mit Uhrlogik 1.0.4 und gegebenenfalls Dashboard 1.0.5: Einstellungen vor dem Neustart wie gewuenscht setzen, im Update-Manager Pruefen/Installieren, HA-Konfiguration pruefen und HA regulaer neu starten. Anschliessend Farben, Helligkeiten, Schalter und Sensor-ID vergleichen. Das bestehende Dashboard bleibt unveraendert. Kein Wemos-Flash erforderlich.

Keine privaten Daten im Archiv. Falls HA keine vorherigen Zustaende gespeichert hat, muessen die Einstellungen erneut gesetzt werden; abrupte Stromausfaelle sind nicht mit einem regulaeren Neustart gleichzusetzen. Archivstruktur, CRC und SHA-256 geprueft; kein Live-Test auf der HA-Instanz. Nicht als Erstinstallation gedacht.
