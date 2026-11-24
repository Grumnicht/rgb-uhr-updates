# Testversion 1.0.3

Diese Version wird bewusst mit **demselben bereits geprüften ZIP-Archiv wie 1.0.2** veröffentlicht. Darin sind die vorhandenen RGB-Uhr-Funktionen und die WhatsApp-Blinkfunktion mit lokal gespeicherter Kontakt-ID enthalten.

**Ziel:** Nach Installation über den RGB-Uhr Update-Manager und anschließendem Home-Assistant-Neustart muss weiterhin 1.0.3 als installiert erkannt werden. Ein erneutes Angebot von 1.0.3 wäre ein Fehler.

**Wichtig:** Die separate Reparatur `/config/rgb_uhr_updater/update_manager.py` aus `RGB_Uhr_UpdateManager_Versionsfix.zip` muss dafür bereits **lokal** eingespielt sein. Der derzeitige Manager installiert seine eigene Python-Datei nicht aus dem Update-ZIP.

Keine private WhatsApp-ID ist im öffentlichen Paket gespeichert. Kein ESPHome-Firmware-Update erforderlich.
