from datetime import datetime, timedelta


def availability(starts, now, closed_dates):
    current = datetime.fromisoformat(now)
    result = {}
    for raw in starts:
        slot = datetime.fromisoformat(raw)
        day = slot.date().isoformat()
        if slot < current or slot > current + timedelta(days=28):
            continue
        if slot.weekday() > 4 or day in closed_dates:
            continue
        if 8 <= slot.hour <= 16:
            result.setdefault(day, []).append(slot.strftime("%H:%M"))
    return result
