"""One app start = one bounded camera wake. No credential persistence beyond app options."""
import argparse
import asyncio
import json
import os
from pathlib import Path
import signal
from functools import partial

import wake_tuya_camera as wake
from lifecycle import monitor_preview


def read_options(path=Path("/data/options.json")):
    options = json.loads(path.read_text(encoding="utf-8-sig"))
    for key in ("email", "password", "country", "device_id"):
        if not isinstance(options.get(key), str) or not options[key].strip():
            raise ValueError("Bitte E-Mail, Passwort, Land und Kamera-ID in der App-Konfiguration ausfüllen.")
    if not options["country"].isdigit():
        raise ValueError("Die Ländervorwahl muss aus Ziffern bestehen, für Deutschland 49.")
    duration = options.setdefault("duration_seconds", 90)
    if type(duration) is not int or not 15 <= duration <= 600:
        raise ValueError("Die Aufweckdauer muss eine ganze Zahl zwischen 15 und 600 Sekunden sein.")
    return options


async def run_once(options):
    # Replace interactive getpass with local app options. Never print the options.
    password = options["password"]

    async def app_login(client_type, session, args):
        client = client_type.for_application(
            wake_account.APPS["tuya-smart"], session,
            username=args.email, max_login_attempts=1,
        )
        await client.login_with_password(password, country_code=args.country)
        return client

    import tuya_account as wake_account
    wake.login = app_login
    duration = options.get("duration_seconds", 90)
    wake.monitor_preview = partial(monitor_preview, duration=duration)
    # Clear inherited interactive credentials: this app uses its configuration only.
    os.environ.pop("TUYA_PASSWORD", None)
    args = argparse.Namespace(app="tuya-smart", email=options["email"].strip(),
                              country=options["country"], device=options["device_id"].strip())
    main_task = asyncio.current_task()
    loop = asyncio.get_running_loop()
    for sig in (signal.SIGTERM, signal.SIGINT):
        try:
            loop.add_signal_handler(sig, main_task.cancel)
        except NotImplementedError:
            pass  # Windows is used only for local tests.
    # A rejected optional TURN relay can be followed by a successful direct connection.
    # Handle that background failure without dumping protocol/session contents.
    def background_error(loop, context):
        error = context.get("exception")
        print("Hinweis: Ein Hintergrund-Verbindungsversuch ist fehlgeschlagen ("
              + type(error).__name__ + "). Der Hauptversuch läuft weiter.", flush=True)
    loop.set_exception_handler(background_error)
    print("Starte Aufweckversuch für die konfigurierte Kamera.", flush=True)
    try:
        # Live time plus a bounded setup allowance; cleanup runs on timeout.
        await asyncio.wait_for(wake.run(args), timeout=duration + 90)
        print("Fertig. Diese Aufweckverbindung ist geschlossen; die Kamera darf wieder schlafen.", flush=True)
    finally:
        for sig in (signal.SIGTERM, signal.SIGINT):
            try:
                loop.remove_signal_handler(sig)
            except NotImplementedError:
                pass


def main():
    try:
        options = read_options()
    except (ValueError, OSError):
        print("Konfiguration fehlt oder ist unvollständig. Bitte die App-Optionen prüfen.", flush=True)
        return 2
    try:
        asyncio.run(run_once(options))
    except asyncio.TimeoutError:
        print("Abbruch: Gesamtzeitlimit des Aufwecklaufs erreicht.", flush=True)
        return 1
    except (asyncio.CancelledError, KeyboardInterrupt):
        print("Aufwecklauf gestoppt; Verbindung wird geschlossen.", flush=True)
        return 0
    except Exception as error:
        # Tuya exceptions can contain account or server details: type only.
        print("Aufwecken fehlgeschlagen: " + type(error).__name__
              + ". Zugangsdaten, Internetverbindung und Kamerastatus prüfen.", flush=True)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
