from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo


_COPENHAGEN = ZoneInfo("Europe/Copenhagen")


def availability(starts, now, closed_dates):
    current = datetime.fromisoformat(now)
    current_utc = current.astimezone(timezone.utc)
    current_local_date = current.astimezone(_COPENHAGEN).date()
    last_local_date = current_local_date + timedelta(days=28)
    closed = set(closed_dates)
    slots_by_date = {}

    for raw in starts:
        slot = datetime.fromisoformat(raw)

        # Compare instants in UTC so the 24-hour requirement remains elapsed
        # time even when the Copenhagen offset changes for daylight saving.
        if slot.astimezone(timezone.utc) < current_utc + timedelta(hours=24):
            continue

        local_slot = slot.astimezone(_COPENHAGEN)
        local_date = local_slot.date()
        if local_date > last_local_date:
            continue
        if local_slot.weekday() > 4 or local_date.isoformat() in closed:
            continue
        if local_slot.hour < 8 or local_slot.hour > 15:
            continue
        if local_slot.minute not in (0, 30):
            continue
        if local_slot.second != 0 or local_slot.microsecond != 0:
            continue

        slots_by_date.setdefault(local_date, set()).add(local_slot.strftime("%H:%M"))

    return {
        local_date.isoformat(): sorted(times)
        for local_date, times in sorted(slots_by_date.items())
    }
