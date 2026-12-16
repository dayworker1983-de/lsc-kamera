"""Shared Smart Life and Tuya Smart account options and login."""
import getpass
import os

from tuya_mobile import TuyaMobileApp, TuyaMobileInvalidAuth, TuyaMobileLoginAttemptsExceeded


class Error(Exception):
    """A message safe to display on the command line."""


APPS = {"smart-life": TuyaMobileApp.SMART_LIFE, "tuya-smart": TuyaMobileApp.TUYA_SMART}


def add_account_arguments(parser):
    parser.add_argument("--app", choices=["auto", *APPS], default=os.environ.get("TUYA_APP", "auto"),
                        help="account app (default: TUYA_APP or auto, Smart Life first)")
    parser.add_argument("--email", default=os.environ.get("TUYA_EMAIL"),
                        required=not os.environ.get("TUYA_EMAIL"), help="account email")
    parser.add_argument("--country", default=os.environ.get("TUYA_COUNTRY"),
                        required=not os.environ.get("TUYA_COUNTRY"),
                        help="account country calling code, e.g. 31")
    parser.add_argument("--device", help="device ID (otherwise choose from the account's device list)")


async def login(client_type, session, args):
    # argparse does not check choices for defaults supplied by the environment.
    if args.app != "auto" and args.app not in APPS:
        raise Error("TUYA_APP must be auto, smart-life or tuya-smart.")
    password = os.environ.get("TUYA_PASSWORD") or getpass.getpass("Account password: ")

    async def attempt(app):
        client = client_type.for_application(app, session, username=args.email, max_login_attempts=1)
        await client.login_with_password(password, country_code=args.country)
        return client

    if args.app != "auto":
        return await attempt(APPS[args.app])
    try:
        return await attempt(TuyaMobileApp.SMART_LIFE)
    except TuyaMobileLoginAttemptsExceeded:
        # This is a subclass of InvalidAuth, but the login budget is exhausted.
        raise
    except TuyaMobileInvalidAuth:
        return await attempt(TuyaMobileApp.TUYA_SMART)
