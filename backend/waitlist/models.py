from django.db import models
from django.utils import timezone
from django.contrib.auth.hashers import make_password, check_password


class UserRole(models.TextChoices):
    ADMIN = 'admin', 'Admin'
    EDITOR = 'editor', 'Editor'
    VIEWER = 'viewer', 'Viewer'


# Core models we're actively using
class TilerCoreUser(models.Model):
    id = models.BigAutoField(db_column='Id', primary_key=True)
    user_name = models.CharField(db_column='UserName', unique=True, max_length=400)
    password_hash = models.TextField(db_column='PasswordHash')
    domain = models.TextField(db_column='Domain', blank=True, null=True)
    email = models.TextField(db_column='Email', blank=True, null=True)
    full_name = models.TextField(db_column='FullName', blank=True, null=True)
    is_deleted = models.BooleanField(db_column='IsDeleted', default=False)
    last_login = models.BigIntegerField(db_column='LastLogin')
    created = models.BigIntegerField(db_column='Created')
    modified = models.BigIntegerField(db_column='Modified')
    time_zone = models.TextField(db_column='TimeZone', blank=True, null=True)
    roles = models.TextField(db_column='Roles', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'TilerCoreUsers'
        verbose_name = 'Tiler Core User'
        verbose_name_plural = 'Tiler Core Users'

    def set_password(self, raw_password):
        self.password_hash = make_password(raw_password)

    def check_password(self, raw_password):
        return check_password(raw_password, self.password_hash)

    def save(self, *args, **kwargs):
        if not self.created:
            import time
            self.created = int(time.time() * 1000)  # Milliseconds
        self.modified = int(time.time() * 1000)  # Milliseconds
        if not self.last_login:
            self.last_login = 0
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.full_name} ({self.user_name})" if self.full_name and self.user_name else (self.user_name or str(self.id))


class BetaUser(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=128)
    email = models.CharField(db_column='Email', unique=True, max_length=400)
    full_name = models.TextField(db_column='FullName', blank=True, null=True)
    time_zone_offset = models.IntegerField(db_column='TimeZoneOffset')
    time_zone = models.TextField(db_column='TimeZone', blank=True, null=True)
    creation_time = models.BigIntegerField(db_column='CreationTime', blank=True, null=True)
    profession = models.TextField(db_column='Profession', blank=True, null=True)
    integrations_db = models.TextField(db_column='Integrations_DB', blank=True, null=True)
    user_case = models.TextField(db_column='UserCase', blank=True, null=True)
    sign_up_flow = models.TextField(db_column='SignUpFlow', blank=True, null=True)
    full_url = models.TextField(db_column='FullUrl', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'BetaUsers'
        verbose_name = 'Beta User'
        verbose_name_plural = 'Beta Users'

    def __str__(self):
        return f"{self.full_name} ({self.email})" if self.full_name else self.email


# Additional database models from inspectdb
class Accesscontrolgroups(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=256)
    isopentoeveryone = models.BooleanField(db_column='IsOpenToEveryOne')
    tileruserid = models.ForeignKey('Aspnetusers', models.DO_NOTHING, db_column='TilerUserId')
    entityid = models.CharField(db_column='EntityId', max_length=256)

    class Meta:
        managed = False
        db_table = 'AccessControlGroups'


class Accessentries(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=256)
    designateduserid = models.ForeignKey('Aspnetusers', models.DO_NOTHING, db_column='DesignatedUserId')
    read = models.BooleanField(db_column='Read')
    readtimeblockonly = models.BooleanField(db_column='ReadTimeBlockOnly')
    write = models.BooleanField(db_column='Write')
    execute = models.BooleanField(db_column='Execute')
    istilable = models.BooleanField(db_column='IsTilable')
    isactive = models.BooleanField(db_column='IsActive')
    owner = models.BooleanField(db_column='Owner')
    accesscontrolid = models.ForeignKey(Accesscontrolgroups, models.DO_NOTHING, db_column='AccessControlId', blank=True, null=True)
    entityid = models.CharField(db_column='EntityId', max_length=256)

    class Meta:
        managed = False
        db_table = 'AccessEntries'
        unique_together = (('designateduserid', 'entityid'),)


class Analyses(models.Model):
    lastupdate_db = models.BigIntegerField(db_column='LastUpdate_DB')
    completionrate_db = models.FloatField(db_column='CompletionRate_DB')
    id = models.OneToOneField('Aspnetusers', models.DO_NOTHING, db_column='Id', primary_key=True)

    class Meta:
        managed = False
        db_table = 'Analyses'


class Analyticsattributes(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=512)
    people_db = models.TextField(db_column='People_DB', blank=True, null=True)
    location_db = models.TextField(db_column='Location_DB', blank=True, null=True)
    objects_db = models.TextField(db_column='Objects_DB', blank=True, null=True)
    entities_db = models.TextField(db_column='Entities_DB', blank=True, null=True)
    tags_db = models.TextField(db_column='Tags_DB', blank=True, null=True)
    taskclassification_db = models.TextField(db_column='TaskClassification_DB', blank=True, null=True)
    tileruserid = models.CharField(db_column='TilerUserId', max_length=512, blank=True, null=True)
    roottilereventid = models.CharField(db_column='RootTilerEventId', max_length=512, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'AnalyticsAttributes'


class Aspnetroles(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=128)
    name = models.CharField(db_column='Name', unique=True, max_length=256)

    class Meta:
        managed = False
        db_table = 'AspNetRoles'


class Aspnetuserclaims(models.Model):
    id = models.AutoField(db_column='Id', primary_key=True)
    userid = models.ForeignKey('Aspnetusers', models.DO_NOTHING, db_column='UserId')
    claimtype = models.TextField(db_column='ClaimType', blank=True, null=True)
    claimvalue = models.TextField(db_column='ClaimValue', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'AspNetUserClaims'


class Aspnetusers(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=128)
    firstname = models.TextField(db_column='FirstName', blank=True, null=True)
    lastname = models.TextField(db_column='LastName', blank=True, null=True)
    othername = models.TextField(db_column='OtherName', blank=True, null=True)
    endofday = models.DateTimeField(db_column='EndOfDay')
    lastschedulemodification = models.DateTimeField(db_column='LastScheduleModification')
    clearallid = models.TextField(db_column='ClearAllId', blank=True, null=True)
    latestid = models.TextField(db_column='LatestId', blank=True, null=True)
    calendartype = models.TextField(db_column='CalendarType', blank=True, null=True)
    timezone_db = models.TextField(db_column='TimeZone_DB', blank=True, null=True)
    beginningofweek = models.IntegerField(db_column='BeginningOfWeek')
    email = models.CharField(db_column='Email', max_length=256, blank=True, null=True)
    emailconfirmed = models.BooleanField(db_column='EmailConfirmed')
    passwordhash = models.TextField(db_column='PasswordHash', blank=True, null=True)
    securitystamp = models.TextField(db_column='SecurityStamp', blank=True, null=True)
    phonenumber = models.TextField(db_column='PhoneNumber', blank=True, null=True)
    phonenumberconfirmed = models.BooleanField(db_column='PhoneNumberConfirmed')
    twofactorenabled = models.BooleanField(db_column='TwoFactorEnabled')
    lockoutenddateutc = models.DateTimeField(db_column='LockoutEndDateUtc', blank=True, null=True)
    lockoutenabled = models.BooleanField(db_column='LockoutEnabled')
    accessfailedcount = models.IntegerField(db_column='AccessFailedCount')
    username = models.CharField(db_column='UserName', unique=True, max_length=256)
    discriminator = models.CharField(db_column='Discriminator', max_length=128)
    timezonedifferencems_db = models.FloatField(db_column='TimeZoneDifferenceMS_DB')
    endfofdaystring = models.TextField(db_column='EndfOfDayString', blank=True, null=True)
    lastknownlongitude = models.FloatField(db_column='LastKnownLongitude')
    lastknownlatitude = models.FloatField(db_column='LastKnownLatitude')
    lastknownlocationverified = models.BooleanField(db_column='LastKnownLocationVerified')
    isdeleted_db = models.BooleanField(db_column='IsDeleted_DB', blank=True, null=True)
    preferredname = models.TextField(db_column='PreferredName', blank=True, null=True)
    dateofbirthutcepochms = models.BigIntegerField(db_column='DateOfBirthUTCEpochMS', blank=True, null=True)
    countrycode = models.TextField(db_column='CountryCode', blank=True, null=True)
    isanonymous_db = models.BooleanField(db_column='IsAnonymous_DB', blank=True, null=True)
    creationtime_db = models.BigIntegerField(db_column='CreationTime_DB', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'AspNetUsers'


class Tilerevents(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=128)
    name = models.TextField(db_column='Name', blank=True, null=True)
    description = models.TextField(db_column='Description', blank=True, null=True)
    start = models.DateTimeField(db_column='Start')
    end = models.DateTimeField(db_column='End')
    tileruserid = models.ForeignKey(Aspnetusers, models.DO_NOTHING, db_column='TilerUserId')
    created_db = models.BigIntegerField(db_column='Created_DB', blank=True, null=True)
    modified_db = models.BigIntegerField(db_column='Modified_DB', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'TilerEvents'


class Locations(models.Model):
    id = models.CharField(db_column='Id', primary_key=True, max_length=128)
    name = models.TextField(db_column='Name', blank=True, null=True)
    address = models.TextField(db_column='Address', blank=True, null=True)
    latitude = models.FloatField(db_column='Latitude', blank=True, null=True)
    longitude = models.FloatField(db_column='Longitude', blank=True, null=True)
    userid = models.ForeignKey(Aspnetusers, models.DO_NOTHING, db_column='UserId')

    class Meta:
        managed = False
        db_table = 'Locations'


# Note: This file contains a subset of all database tables
# For full database schema, see all_database_models.py
# Additional models can be added as needed for specific functionality