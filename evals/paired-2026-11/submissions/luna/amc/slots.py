from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo


COPENHAGEN = ZoneInfo("Europe/Copenhagen")


def availability(starts, now, closed_dates):
    current = datetime.fromisoformat(now)
    current_utc = current.astimezone(timezone.utc)
    earliest_utc = current_utc + timedelta(hours=24)
    last_date = current.astimezone(COPENHAGEN).date() + timedelta(days=28)
    closed = set(closed_dates)
    result = {}

    for raw in starts:
        slot = datetime.fromisoformat(raw)
        slot_utc = slot.astimezone(timezone.utc)
        if slot_utc < earliest_utc:
            continue

        local = slot.astimezone(COPENHAGEN)
        day = local.date().isoformat()
        if local.date() > last_date:
            continue
        if local.weekday() > 4 or day in closed:
            continue
        if not (8 <= local.hour < 16):
            continue
        if local.minute not in (0, 30) or local.second != 0 or local.microsecond != 0:
            continue

        result.setdefault(day, set()).add(local.strftime("%H:%M"))

    return {day: sorted(times) for day, times in sorted(result.items())}
