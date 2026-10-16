from django.contrib import admin

from .models import SchoolClass


@admin.register(SchoolClass)
class SchoolClassAdmin(admin.ModelAdmin):
    list_display = ("name", "department", "academic_year", "class_teacher", "supervisor", "status")
    list_filter = ("status", "department", "academic_year")
    search_fields = ("name", "class_teacher__username", "supervisor__username")
    ordering = ("name", "academic_year")
    readonly_fields = ("created_at", "updated_at")