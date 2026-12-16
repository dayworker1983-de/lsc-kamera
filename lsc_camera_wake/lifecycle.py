"""Bound the live connection, measuring from successful connection rather than login."""
import asyncio


async def monitor_preview(connected, pc, emit=print, duration=90, connect_timeout=45,
                          interval=1, on_active=None):
    if not connected.is_set():
        try:
            await asyncio.wait_for(connected.wait(), timeout=connect_timeout)
        except asyncio.TimeoutError:
            raise RuntimeError("Die Kamera hat keine Livebild-Verbindung aufgebaut.") from None
    if on_active:
        on_active()
    emit(f"Kamera ist wach. Aufweckverbindung bleibt {duration:g} Sekunden aktiv.", flush=True)
    end = asyncio.get_running_loop().time() + duration
    while True:
        remaining = end - asyncio.get_running_loop().time()
        if remaining <= 0:
            break
        await asyncio.sleep(min(interval, remaining))
        if pc.connectionState != "connected":
            raise RuntimeError("Die Livebild-Verbindung wurde vorzeitig getrennt.")
    emit(f"{duration:g} Sekunden beendet. Die Aufweckverbindung wird geschlossen.", flush=True)
