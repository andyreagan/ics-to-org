from pathlib import Path

from src.ics_sync import fetch_ics


def test_local_calendar_uri(tmp_path: Path) -> None:
    path = tmp_path / "work #1 100%.ics"
    path.write_bytes(b"BEGIN:VCALENDAR\r\nVERSION:2.0\r\nEND:VCALENDAR\r\n")
    assert fetch_ics(path.as_uri())["VERSION"] == "2.0"
    assert fetch_ics(str(path))["VERSION"] == "2.0"
