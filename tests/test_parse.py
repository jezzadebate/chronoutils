import unittest
from datetime import datetime, timezone

from chronoutils.parse import parse_timestamp


class ParseTimestampTests(unittest.TestCase):
    def test_parses_date_only(self):
        self.assertEqual(
            parse_timestamp("2026-07-01"),
            datetime(2026, 7, 1, tzinfo=timezone.utc),
        )

    def test_parses_explicit_offset(self):
        result = parse_timestamp("2026-07-01T08:15:00+0200")
        self.assertEqual(result.utcoffset().total_seconds(), 7200)

    def test_parses_naive_datetime_as_utc(self):
        self.assertEqual(
            parse_timestamp("2026-07-01 08:15:00"),
            datetime(2026, 7, 1, 8, 15, tzinfo=timezone.utc),
        )

    def test_parses_zulu_suffix(self):
        self.assertEqual(
            parse_timestamp("2026-07-01T08:15:00Z"),
            datetime(2026, 7, 1, 8, 15, tzinfo=timezone.utc),
        )

    def test_rejects_garbage(self):
        with self.assertRaises(ValueError):
            parse_timestamp("not a timestamp")
