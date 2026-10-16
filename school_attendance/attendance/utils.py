from decimal import Decimal, ROUND_HALF_UP

from django.conf import settings

from .models import AttendanceRecord


def _is_attended(status, late_counts_as_attended=None, excused_counts_as_attended=None):
    late_counts = settings.LATE_COUNTS_AS_ATTENDED if late_counts_as_attended is None else late_counts_as_attended
    excused_counts = settings.EXCUSED_COUNTS_AS_ATTENDED if excused_counts_as_attended is None else excused_counts_as_attended
    return status == AttendanceRecord.Status.PRESENT or (
        status == AttendanceRecord.Status.LATE and late_counts
    ) or (status == AttendanceRecord.Status.EXCUSED and excused_counts)


def _percentage(attended, recorded):
    if not recorded:
        return Decimal("0.00")
    return (Decimal(attended) * Decimal("100") / Decimal(recorded)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)


def calculate_session_percentage(records, session, **options):
    statuses = [getattr(record, f"{session}_status") for record in records]
    attended = sum(_is_attended(status, **options) for status in statuses)
    return _percentage(attended, len(statuses))


def calculate_daily_percentage(attendance, **options):
    attended = sum(
        _is_attended(status, **options)
        for status in (attendance.morning_status, attendance.afternoon_status)
    )
    return _percentage(attended, 2)


def calculate_class_daily_percentage(records, **options):
    session_count = len(records) * 2
    attended = sum(
        _is_attended(status, **options)
        for record in records
        for status in (record.morning_status, record.afternoon_status)
    )
    return _percentage(attended, session_count)


def calculate_weekly_percentage(records, **options):
    statuses = [
        status
        for record in records
        for status in (record.morning_status, record.afternoon_status)
    ]
    attended = sum(_is_attended(status, **options) for status in statuses)
    return _percentage(attended, len(statuses))


def calculate_class_weekly_percentage(records, **options):
    return calculate_weekly_percentage(records, **options)