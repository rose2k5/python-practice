from django.contrib import admin

from .models import AttendanceAuditLog, AttendanceRecord, AttendanceVerification


@admin.register(AttendanceRecord)
class AttendanceRecordAdmin(admin.ModelAdmin):
    list_display = ("student", "school_class", "date", "morning_status", "afternoon_status", "daily_percentage")
    list_filter = ("date", "school_class", "morning_status", "afternoon_status")
    search_fields = ("student__student_id", "student__full_name")
    ordering = ("-date", "student__student_id")
    readonly_fields = ("daily_percentage", "created_at", "updated_at")


@admin.register(AttendanceVerification)
class AttendanceVerificationAdmin(admin.ModelAdmin):
    list_display = ("school_class", "date", "teacher", "supervisor", "status")
    list_filter = ("status", "date", "school_class")
    search_fields = ("school_class__name", "teacher__username", "supervisor__username")
    ordering = ("-date",)
    readonly_fields = ("created_at", "updated_at", "teacher_signed_at", "supervisor_signed_at")


@admin.register(AttendanceAuditLog)
class AttendanceAuditLogAdmin(admin.ModelAdmin):
    list_display = ("attendance", "user", "action", "created_at")
    list_filter = ("action", "created_at")
    search_fields = ("user__username", "reason")
    readonly_fields = ("created_at",)