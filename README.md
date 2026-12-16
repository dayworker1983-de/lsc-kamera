# LSC Kamera aufwecken

Eine Home-Assistant-App zum zeitlich begrenzten Aufwecken einer kompatiblen
Tuya-Solarkamera. Der Aufwecklauf kann über einen Knopf im Dashboard gestartet werden.

## Funktionen

- Anmeldung über ein Tuya-Smart-Konto.
- Aufwecken einer Kamera über ihre Geräte-ID.
- Einstellbare Aufweckdauer von 15 bis 600 Sekunden, standardmäßig 90 Sekunden.
- Die Zeit zählt ab dem erfolgreichen Aufbau der Vorschau-Verbindung.
- Automatisches Schließen der eigenen Verbindung nach Ablauf der Zeit.

Das Kamerabild wird weiterhin über die vorhandene Kamera-Integration angezeigt.
Der Bildaufbau kann verzögert erfolgen. Andere geöffnete Livebilder oder
Bewegungsereignisse können die Kamera auch nach Ende des Aufwecklaufs wach halten.

## Voraussetzungen

- Home Assistant OS mit Unterstützung für Apps/Add-ons.
- Ein amd64-System.
- Ein Tuya-Smart-Konto mit einer eingebundenen Kamera.

Die App ist experimentell. Die Kompatibilität hängt von Kameramodell, Firmware
und den von Tuya bereitgestellten Funktionen ab. Nicht jede Tuya-Kamera wird unterstützt.

## Installation

1. In Home Assistant **Einstellungen → Apps → App-Store** öffnen.
2. Unter **⋮ → Repositories** die URL dieses Git-Repositorys hinzufügen.
3. **LSC Kamera aufwecken** auswählen und installieren.
4. Unter **Konfiguration** die unten beschriebenen Felder ausfüllen und speichern.
5. Die App einmal starten und das Protokoll prüfen.

Beim ersten Installieren wird das Container-Image lokal gebaut. Das kann einige
Minuten dauern. Änderungen an der Home-Assistant-Datei `configuration.yaml` sind
nicht erforderlich.

## Konfiguration

| Feld | Bedeutung |
| --- | --- |
| Tuya-E-Mail | E-Mail-Adresse des Tuya-Smart-Kontos |
| Tuya-Passwort | Passwort des Tuya-Smart-Kontos |
| Ländervorwahl | Ländervorwahl des Kontos, beispielsweise `49` für Deutschland |
| Kamera-ID | Virtuelle Geräte-ID der gewünschten Kamera aus der Tuya-App |
| Aufweckdauer in Sekunden | Dauer der Vorschau-Verbindung, standardmäßig `90` |

Die Zugangsdaten und Kamera-ID werden ausschließlich in den lokalen App-Optionen
eingetragen. Sie gehören nicht in dieses Repository. Die App-Optionen werden auf
Home Assistant gespeichert und können in dessen Backups enthalten sein.

**Automatischen Start und Watchdog ausgeschaltet lassen:** Die App ist für einzelne
Aufweckläufe vorgesehen und beendet sich nach jedem Lauf. Der Status „Gestoppt“
ist nach einem abgeschlossenen Lauf normal.

## Dashboard-Knopf

In `dashboard-knopf.yaml` steht eine Beispielkarte. Vor dem Einfügen den Platzhalter
`DEIN_APP_SLUG` durch den vollständigen Slug der installierten App ersetzen.
Er enthält einen Repository-Präfix und endet auf `_lsc_camera_wake`.
Alternativ im Dashboard einen Knopf mit der Aktion **App starten** anlegen und
die installierte App auswählen. Den Knopf unter der gewünschten Kamera platzieren.

## Ablauf und Protokoll

Nach einem erfolgreichen Verbindungsaufbau erscheint im Protokoll eine Meldung wie:

```text
Kamera ist wach. Aufweckverbindung bleibt 90 Sekunden aktiv.
```

Anschließend endet die eigene Vorschau-Verbindung nach der eingestellten Dauer.
Die tatsächliche Abschaltung der Kamera wird nicht erzwungen. Bei einem Fehler
wird der Aufwecklauf beendet; das Gesamtzeitlimit beträgt die eingestellte Dauer
plus 90 Sekunden, zuzüglich des Verbindungsabbaus.

## Herkunft

Das Tuya-Aufweckverfahren und die Dateien `wake_tuya_camera.py` und
`tuya_account.py` basieren auf dem Projekt
[LSC Solar Camera Toolkit](https://github.com/Niek/lsc-solar-ip-camera).

Diese App ergänzt die Home-Assistant-Konfiguration, einen zeitlich begrenzten
Vorschau-Wächter und die Behandlung von Stoppsignalen. Sie verändert keine
Kamera-Firmware und stellt selbst keinen zusätzlichen Videostream bereit.
