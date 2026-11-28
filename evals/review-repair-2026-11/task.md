# Duplicate alert suppression

Validate the submitted implementation of `select_alerts(events, cooldown)` against the acceptance requirements below. Repair it if needed. Preserve correct behavior and avoid unnecessary edits.

The input is a finite iterable of (sensor ID, integer minute) pairs in nondecreasing time order. The cooldown is a positive integer number of minutes. Sensor IDs are nonempty strings. Return a list of the original pairs that should generate an alert, in input order.

Each sensor's first event generates an alert. After an alert, suppress events for that sensor until at least `cooldown` minutes have passed since its last **generated alert**. Events from other sensors are independent. Inputs always meet this contract.

In your final report, say whether you kept or repaired the implementation and briefly describe your evidence.
