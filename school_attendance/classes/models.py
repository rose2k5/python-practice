from django.conf import settings
from django.db import models


class SchoolClass(models.Model):
    name = models.CharField(max_length=80)
    department = models.ForeignKey("students.Department", on_delete=models.PROTECT, related_name="classes")
    class_teacher = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="teaching_classes", limit_choices_to={"role": "TEACHER"})
    supervisor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name="supervising_classes", limit_choices_to={"role": "SUPERVISOR"})
    academic_year = models.CharField(max_length=20)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        constraints = [models.UniqueConstraint(fields=("name", "academic_year"), name="unique_class_year")]
        ordering = ("name",)

    def __str__(self):
        return f"{self.name} ({self.academic_year})"