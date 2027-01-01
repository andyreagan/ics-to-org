from datetime import datetime, timedelta

from icalendar import Event

from src.ics_sync import parse_ics_event


def test_duration_supplies_timed_event_end() -> None:
    event = Event()
    event.add("UID", "duration-example")
    event.add("DTSTART", datetime(2026, 1, 15, 10, 0))
    event.add("DURATION", timedelta(minutes=45))

    parsed = parse_ics_event(event)
    assert parsed is not None
    assert parsed.end == datetime(2026, 1, 15, 10, 45)
    assert not parsed.is_all_day
    assert "10:00-10:45" in parsed.to_org_timestamp()
