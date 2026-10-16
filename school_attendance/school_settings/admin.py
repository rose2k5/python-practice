from django.contrib import admin

from .models import SchoolSetting


@admin.register(SchoolSetting)
class SchoolSettingAdmin(admin.ModelAdmin):
    list_display = ("school_name", "late_counts_as_attended", "excused_counts_as_attended", "updated_at")
    readonly_fields = ("updated_at",)