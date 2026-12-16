# LSC Kamera aufwecken – Home Assistant App

Vorbereitet für Pierres Home Assistant OS (amd64) und die bereits am PC erfolgreich
getestete Tuya-Solarkamera. Noch nicht auf Home Assistant installiert oder dort als
Container getestet. Version 0.1.0 ist ein erster Teststand.

Ein Start der App meldet sich bei Tuya Smart an, weckt genau die konfigurierte
Kamera und hält nach erfolgreichem Verbindungsaufbau die Vorschau für die eingestellte Dauer offen (Standard: 90 Sekunden).
Danach wird die Verbindung aufgeräumt und der App-Prozess beendet. Ohne erfolgreiche
Verbindung läuft der Versuch insgesamt höchstens die eingestellte Dauer plus ungefähr 90 Sekunden, zuzüglich
Verbindungsabbau. Ein App-Start weckt nur eine Kamera. Die App startet standardmäßig
nicht beim Booten. Watchdog und automatischen Start bitte ausgeschaltet lassen.

Das Kamerabild bleibt in der vorhandenen Tuya-Kamerakarte. Der Knopf kann direkt
darunter in einen vertikalen Stapel eingefügt werden. Die App beendet nur ihre eigene
Vorschau; ein anderweitig geöffnetes Livebild oder Bewegung kann die Kamera weiter
wach halten. Eine sekundengenaue Abschaltung der Kamera selbst wird nicht erzwungen.

## Installation über ein Git-Repository

Home Assistant erwartet ein klonbares Git-Repository, keine ZIP-Download-URL und
keinen gewöhnlichen Synology-Freigabelink. Die Struktur dieses Ordners ist bereits
vorbereitet: `repository.yaml` liegt im Stammverzeichnis, `lsc_camera_wake/` enthält
die App. Diese Dateien können beispielsweise in ein eigenes GitHub-Repository.
Zugangsdaten gehören ausschließlich später in die lokalen App-Optionen, niemals
in das Repository. Auch die konkrete Kamera-ID lässt sich dort ändern.

In Home Assistant unter Einstellungen → Apps → App-Store → ⋮ → Repositories
die URL des echten Git-Repositorys hinzufügen. Danach „LSC Kamera aufwecken“
installieren. Der erste Build lädt Python und die festgelegten Paketversionen.
Das wurde lokal auf Windows importiert und geprüft; ein Linux-Container-Build
muss bei der ersten Installation noch verifiziert werden.

Bei Installation aus einem Git-Repository bekommt die App einen Repository-Präfix
statt `local_`. Den tatsächlichen Slug aus der App-URL übernehmen und im Dashboard-
Knopf anstelle von `local_lsc_camera_wake` eintragen. Im Aktionseditor kann die
installierte App auch über die Auswahl für „App starten“ gewählt werden.

## Alternative: lokale Installation ohne Git-Hosting

1. Offizielle App „Samba share“ installieren. Dort eigenen Benutzernamen und
   ein Passwort setzen und die Freigabe `local_apps` (älter: `addons`) einschalten.
2. Unter Windows im Explorer `\\192.168.178.76\local_apps` öffnen. Bei älteren
   Versionen stattdessen `\\192.168.178.76\addons` verwenden.
3. Nur den Ordner `lsc_camera_wake` samt Inhalt in diese Freigabe kopieren.
4. Im Home-Assistant-App-Store oben rechts nach Updates suchen, dann neu laden.
   Unter „Lokale Apps“ die „LSC Kamera aufwecken“ installieren.

## Einrichten und testen

Unter Konfiguration Tuya-E-Mail und Tuya-Passwort lokal eintragen. Land ist die
Ländervorwahl des Kontos (Deutschland: 49). Die Kamera-ID ist für Pierres Kamera
bereits vorbelegt. „Aufweckdauer in Sekunden“ ist zwischen 15 und 600 einstellbar; Standard 90. Eine Änderung gilt beim nächsten Start. Passwort wird in den App-Optionen auf Home Assistant gespeichert;
der Code gibt es nicht in Protokollen aus. Backups der App können diese Optionen
enthalten.

Speichern, dann einmal Starten. Im Protokoll auf
„Kamera ist wach. Aufweckverbindung bleibt 90 Sekunden aktiv.“ achten.
Nach Ablauf muss die App wieder gestoppt sein. Erst nach diesem erfolgreichen Test
den Inhalt von `dashboard-knopf.yaml` als manuelle Karte direkt unter die Kamera
setzen. Alternativ `dashboard-mit-kamera.yaml` als fertigen Stapel verwenden.
Bei Repository-Installation vorher den Slug wie oben beschrieben anpassen.

## Herkunft

Das getestete Aufweckverfahren und die Dateien `wake_tuya_camera.py` und
`tuya_account.py` stammen aus:
https://github.com/Niek/lsc-solar-ip-camera

Lokale Anpassung: Der dort unbegrenzte Vorschau-Wächter ruft hier `lifecycle.py`
auf. `runner.py` liest lokale App-Optionen, begrenzt den Gesamtversuch und räumt
bei einem Stoppsignal auf. Keine Firmware-Änderung, kein Mikrofonstream vom PC,
keine Änderung an `configuration.yaml`. Dieses Paket ist für private lokale Tests
vorbereitet. Vor einer öffentlichen Veröffentlichung die Lizenzlage der
übernommenen Quelldateien klären; im Upstream wurde hier keine Lizenz zugesichert.
