from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Copenhagen")
OPEN = time(8, 0)
LAST_START = time(15, 30)


def availability(starts, now, closed_dates):
    current = datetime.fromisoformat(now)
    if current.tzinfo is None:
        raise ValueError("now must include a UTC offset")
    now_local_date = current.astimezone(TZ).date()
    last_day = now_local_date + timedelta(days=28)
    earliest = current + timedelta(hours=24)
    closed = set(closed_dates)

    seen = set()
    for raw in starts:
        slot = datetime.fromisoformat(raw)
        if slot.tzinfo is None:
            continue
        if slot.second or slot.microsecond or slot.minute not in (0, 30):
            continue
        if slot < earliest:
            continue
        local = slot.astimezone(TZ)
        local_date = local.date()
        if local_date > last_day:
            continue
        if local_date.weekday() > 4 or local_date.isoformat() in closed:
            continue
        local_time = local.time().replace(tzinfo=None)
        if local_time < OPEN or local_time > LAST_START:
            continue
        seen.add(local.replace(tzinfo=None))

    result = {}
    for local in sorted(seen):
        day = local.date().isoformat()
        result.setdefault(day, []).append(local.strftime("%H:%M"))
    return result
