from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    phone = models.CharField(max_length=15, blank=True)
    badge_number = models.CharField(max_length=20, blank=True)

    ROLE_CHOICES = (
        ('admin', 'Administrator'),
        ('officer', 'Police Officer'),
        ('investigator', 'Investigator'),
    )

    role = models.CharField(
        max_length=20,
        choices=ROLE_CHOICES,
        default='officer'
    )


class FIR(models.Model):

    CRIME_TYPES = (
        ("Theft", "Theft"),
        ("Robbery", "Robbery"),
        ("Fraud", "Fraud"),
        ("Murder", "Murder"),
        ("Cyber Crime", "Cyber Crime"),
        ("Other", "Other"),
    )

    STATUS = (
        ("Pending", "Pending"),
        ("Investigating", "Investigating"),
        ("Solved", "Solved"),
    )

    fir_number = models.CharField(max_length=20, unique=True)

    complainant = models.CharField(max_length=100)

    crime_type = models.CharField(
        max_length=50,
        choices=CRIME_TYPES
    )

    location = models.CharField(max_length=200)

    description = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS,
        default="Pending"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.fir_number
    

class Criminal(models.Model):

    GENDER_CHOICES = [
        ("Male", "Male"),
        ("Female", "Female"),
        ("Other", "Other"),
    ]

    STATUS_CHOICES = [
        ("Wanted", "Wanted"),
        ("Arrested", "Arrested"),
        ("Released", "Released"),
    ]

    full_name = models.CharField(max_length=100)
    alias = models.CharField(max_length=100, blank=True)

    age = models.PositiveIntegerField()

    gender = models.CharField(
        max_length=10,
        choices=GENDER_CHOICES
    )

    crime = models.CharField(max_length=150)

    address = models.TextField()

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Wanted"
    )

    arrest_date = models.DateField(
        null=True,
        blank=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.full_name    
    

class PoliceOfficer(models.Model):

    RANK_CHOICES = [
        ("Constable", "Constable"),
        ("Head Constable", "Head Constable"),
        ("Sub Inspector", "Sub Inspector"),
        ("Inspector", "Inspector"),
        ("DSP", "DSP"),
        ("SP", "SP"),
    ]

    full_name = models.CharField(max_length=100)

    badge_number = models.CharField(
        max_length=30,
        unique=True
    )

    rank = models.CharField(
        max_length=30,
        choices=RANK_CHOICES
    )

    phone = models.CharField(
        max_length=15,
        blank=True
    )

    email = models.EmailField(
        blank=True
    )

    station = models.CharField(
        max_length=100
    )

    joined_on = models.DateField()

    is_active = models.BooleanField(
        default=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return f"{self.rank} {self.full_name}"



class Investigation(models.Model):

    STATUS_CHOICES = [
        ("Pending", "Pending"),
        ("In Progress", "In Progress"),
        ("Completed", "Completed"),
    ]

    fir = models.ForeignKey(
        FIR,
        on_delete=models.CASCADE,
    )

    officer = models.ForeignKey(
        PoliceOfficer,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="investigations",
    )

    criminal = models.ForeignKey(
        Criminal,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name="investigations",
    )

    investigation_date = models.DateField()

    notes = models.TextField()

    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="Pending",
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        officer = self.officer.full_name if self.officer else "Not Assigned"
        return f"{self.fir.fir_number} - {officer}"



class Evidence(models.Model):

    EVIDENCE_TYPES = [
        ("Document", "Document"),
        ("Photo", "Photo"),
        ("Video", "Video"),
        ("Weapon", "Weapon"),
        ("Mobile", "Mobile"),
        ("Laptop", "Laptop"),
        ("DNA Sample", "DNA Sample"),
        ("Blood Sample", "Blood Sample"),
        ("Other", "Other"),
    ]

    investigation = models.ForeignKey(
        Investigation,
        on_delete=models.CASCADE,
        related_name="evidences",
    )

    title = models.CharField(max_length=150)

    evidence_type = models.CharField(
        max_length=30,
        choices=EVIDENCE_TYPES,
    )

    description = models.TextField()

    collected_on = models.DateField()

    created_at = models.DateTimeField(
        auto_now_add=True,
    )

    def __str__(self):
        return self.title