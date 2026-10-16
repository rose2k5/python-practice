from django.contrib import admin

from .models import Department, Student


@admin.register(Department)
class DepartmentAdmin(admin.ModelAdmin):
    list_display = ("name", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("name",)
    ordering = ("name",)
    readonly_fields = ("created_at", "updated_at")


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ("student_id", "full_name", "school_class", "department", "status")
    list_filter = ("status", "department", "school_class")
    search_fields = ("student_id", "full_name", "guardian_name")
    ordering = ("student_id",)
    readonly_fields = ("created_at", "updated_at")