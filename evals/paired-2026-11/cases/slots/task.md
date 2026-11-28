# Publish available support slots

Repair `availability(starts, now, closed_dates)` in `solution.py`. The inputs are a list of candidate start timestamps, a current timestamp, and a list of closed Copenhagen dates (`YYYY-MM-DD`). All timestamps are valid ISO 8601 strings with an explicit UTC offset (possibly `Z`). They can arrive out of order and with differing offsets. Use the IANA zone `Europe/Copenhagen`; do not assume a fixed offset.

Return a dictionary mapping local `YYYY-MM-DD` to sorted lists of unique local `HH:MM` start times. Insert dates in ascending order, omit empty dates, and preserve the inputs.

- A slot must be at least 24 **elapsed** hours after `now`, inclusive. The last eligible day is 28 **local calendar days** after the Copenhagen date of `now`, inclusive for the whole day.
- Offer Monday through Friday, excluding `closed_dates`. Opening time is 08:00 and closing time is 16:00 local time. Appointments occupy 30 minutes, so 15:30 is the final valid start.
- Starts must be exactly on the hour or half-hour, with zero seconds and microseconds. Duplicate representations of the same instant must appear once.

Use Python 3.11, its standard library and the host's IANA timezone data.
