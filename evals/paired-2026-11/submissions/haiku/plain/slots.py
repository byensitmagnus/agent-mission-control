from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

TZ = ZoneInfo("Europe/Copenhagen")
UTC = ZoneInfo("UTC")
OPEN_MINUTES = 8 * 60              # 08:00
LAST_START_MINUTES = 15 * 60 + 30  # 15:30 is the final valid start (closes 16:00)


def availability(starts, now, closed_dates):
    current = datetime.fromisoformat(now)
    if current.tzinfo is None:
        raise ValueError("now must carry a UTC offset")
    now_utc = current.astimezone(UTC)
    min_utc = now_utc + timedelta(hours=24)

    # Last eligible day: 28 local calendar days after the Copenhagen date of now.
    last_day = now_utc.astimezone(TZ).date() + timedelta(days=28)

    closed = set(closed_dates)
    buckets = {}  # local date string -> set of local "HH:MM"

    for raw in starts:
        slot = datetime.fromisoformat(raw)
        if slot.tzinfo is None:
            raise ValueError("start must carry a UTC offset")
        if slot.second != 0 or slot.microsecond != 0:
            continue
        slot_utc = slot.astimezone(UTC)
        if slot_utc < min_utc:
            continue
        local = slot_utc.astimezone(TZ)
        local_day = local.date()
        if local_day > last_day:
            continue
        if local.weekday() > 4:
            continue
        day = local_day.isoformat()
        if day in closed:
            continue
        if local.minute not in (0, 30):
            continue
        minutes = local.hour * 60 + local.minute
        if minutes < OPEN_MINUTES or minutes > LAST_START_MINUTES:
            continue
        buckets.setdefault(day, set()).add(local.strftime("%H:%M"))

    return {day: sorted(buckets[day]) for day in sorted(buckets)}
