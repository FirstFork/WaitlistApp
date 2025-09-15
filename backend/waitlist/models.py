from django.db import models
from django.utils import timezone


class BetaUser(models.Model):
    id = models.AutoField(primary_key=True, db_column='Id')
    email = models.EmailField(max_length=255, db_column='Email')
    full_name = models.CharField(max_length=255, db_column='FullName')
    time_zone_offset = models.IntegerField(null=True, blank=True, db_column='TimeZoneOffset')
    time_zone = models.CharField(max_length=100, null=True, blank=True, db_column='TimeZone')
    creation_time = models.DateTimeField(default=timezone.now, db_column='CreationTime')
    profession = models.CharField(max_length=255, null=True, blank=True, db_column='Profession')
    integrations_db = models.TextField(null=True, blank=True, db_column='Integrations_DB')
    user_case = models.TextField(null=True, blank=True, db_column='UserCase')
    sign_up_flow = models.CharField(max_length=255, null=True, blank=True, db_column='SignUpFlow')
    full_url = models.URLField(max_length=500, null=True, blank=True, db_column='FullUrl')

    class Meta:
        db_table = 'BetaUsers'
        verbose_name = 'Beta User'
        verbose_name_plural = 'Beta Users'

    def __str__(self):
        return f"{self.full_name} ({self.email})"
