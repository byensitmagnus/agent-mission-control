def select_alerts(events, cooldown):
    selected = []
    previous = {}
    for sensor, minute in events:
        if sensor not in previous or minute - previous[sensor] >= cooldown:
            selected.append((sensor, minute))
            previous[sensor] = minute
    return selected
