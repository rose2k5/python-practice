from decimal import Decimal, ROUND_HALF_UP

from django.conf import settings
from django.db import models


class AttendanceRecord(models.Model):
    class Status(models.TextChoices):
        PRESENT = "PRESENT", "Present"
        ABSENT = "ABSENT", "Absent"
        LATE = "LATE", "Late"
        EXCUSED = "EXCUSED", "Excused"

    student = models.ForeignKey("students.Student", on_delete=models.PROTECT, related_name="attendance_records")
    school_class = models.ForeignKey("classes.SchoolClass", on_delete=models.PROTECT, related_name="attendance_records")
    date = models.DateField()
    morning_status = models.CharField(max_length=10, choices=Status.choices)
    afternoon_status = models.CharField(max_length=10, choices=Status.choices)
    daily_percentage = models.DecimalField(max_digits=5, decimal_places=2, editable=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=("student", "school_class", "date"), name="unique_student_class_date")]
        ordering = ("date", "student__student_id")

    def save(self, *args, **kwargs):
        attended_statuses = {self.Status.PRESENT}
        if settings.LATE_COUNTS_AS_ATTENDED:
            attended_statuses.add(self.Status.LATE)
        if settings.EXCUSED_COUNTS_AS_ATTENDED:
            attended_statuses.add(self.Status.EXCUSED)
        attended_sessions = sum(
            status in attended_statuses
            for status in (self.morning_status, self.afternoon_status)
        )
        self.daily_percentage = (
            Decimal(attended_sessions * 100) / Decimal("2")
        ).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
        super().save(*args, **kwargs)


class AttendanceVerification(models.Model):
    class Status(models.TextChoices):
        DRAFT = "DRAFT", "Draft"
        TEACHER_VERIFIED = "TEACHER_VERIFIED", "Teacher Verified"
        RETURNED_FOR_CORRECTION = "RETURNED_FOR_CORRECTION", "Returned for Correction"
        FULLY_VERIFIED = "FULLY_VERIFIED", "Fully Verified"

    school_class = models.ForeignKey("classes.SchoolClass", on_delete=models.PROTECT, related_name="verifications")
    date = models.DateField()
    teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="teacher_verifications")
    teacher_signed = models.BooleanField(default=False)
    teacher_signed_at = models.DateTimeField(null=True, blank=True)
    supervisor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="supervisor_verifications")
    supervisor_signed = models.BooleanField(default=False)
    supervisor_signed_at = models.DateTimeField(null=True, blank=True)
    status = models.CharField(max_length=30, choices=Status.choices, default=Status.DRAFT)
    correction_reason = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=("school_class", "date"), name="unique_class_date_verification")]


class AttendanceAuditLog(models.Model):
    class Action(models.TextChoices):
        CREATED = "CREATED", "Created"
        UPDATED = "UPDATED", "Updated"
        TEACHER_SIGNED = "TEACHER_SIGNED", "Teacher Signed"
        RETURNED = "RETURNED", "Returned"
        SUPERVISOR_SIGNED = "SUPERVISOR_SIGNED", "Supervisor Signed"
        REOPENED = "REOPENED", "Reopened"

    attendance = models.ForeignKey(AttendanceVerification, on_delete=models.CASCADE, related_name="audit_logs")
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT)
    action = models.CharField(max_length=30, choices=Action.choices)
    reason = models.TextField(blank=True)
    previous_status = models.CharField(max_length=30, blank=True)
    new_status = models.CharField(max_length=30, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)