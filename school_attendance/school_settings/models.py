from django.db import models


class SchoolSetting(models.Model):
    school_name = models.CharField(max_length=200, default="Greenfield International College")
    late_counts_as_attended = models.BooleanField(default=False)
    excused_counts_as_attended = models.BooleanField(default=False)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.school_name