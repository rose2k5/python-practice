from types import SimpleNamespace
from unittest import TestCase

from .utils import (
    calculate_class_daily_percentage,
    calculate_daily_percentage,
    calculate_weekly_percentage,
)


class AttendanceCalculationTests(TestCase):
    def make_record(self, morning, afternoon):
        return SimpleNamespace(morning_status=morning, afternoon_status=afternoon)

    def test_daily_percentage_uses_both_sessions(self):
        record = self.make_record("PRESENT", "ABSENT")
        self.assertEqual(calculate_daily_percentage(record), 50)

    def test_class_percentage_uses_underlying_sessions(self):
        records = [
            self.make_record("PRESENT", "PRESENT"),
            self.make_record("PRESENT", "ABSENT"),
        ]
        self.assertEqual(calculate_class_daily_percentage(records), 75)

    def test_weekly_percentage_does_not_average_daily_percentages(self):
        records = [
            self.make_record("PRESENT", "PRESENT"),
            self.make_record("PRESENT", "ABSENT"),
            self.make_record("ABSENT", "ABSENT"),
        ]
        self.assertEqual(calculate_weekly_percentage(records), 50)

    def test_late_and_excused_are_configurable(self):
        record = self.make_record("LATE", "EXCUSED")
        self.assertEqual(calculate_daily_percentage(record), 0)
        self.assertEqual(
            calculate_daily_percentage(
                record,
                late_counts_as_attended=True,
                excused_counts_as_attended=True,
            ),
            100,
        )