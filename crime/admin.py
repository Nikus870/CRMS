from django.contrib import admin
from .models import User, FIR
from .models import User, FIR, Criminal, PoliceOfficer
#investigation

from .models import User, FIR, Criminal, PoliceOfficer, Investigation
from .models import Evidence

@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = (
        "username",
        "role",
        "badge_number",
        "is_staff",
    )


@admin.register(FIR)
class FIRAdmin(admin.ModelAdmin):
    list_display = (
        "fir_number",
        "complainant",
        "crime_type",
        "status",
        "created_at",
    )

    search_fields = (
        "fir_number",
        "complainant",
    )

    list_filter = (
        "crime_type",
        "status",
    )


@admin.register(Criminal)
class CriminalAdmin(admin.ModelAdmin):
    list_display = (
        "full_name",
        "crime",
        "status",
        "arrest_date",
    )

    search_fields = (
        "full_name",
        "crime",
    )

    list_filter = (
        "status",
        "gender",
    )



@admin.register(PoliceOfficer)
class PoliceOfficerAdmin(admin.ModelAdmin):

    list_display = (
        "full_name",
        "badge_number",
        "rank",
        "station",
        "is_active",
    )

    search_fields = (
        "full_name",
        "badge_number",
        "station",
    )

    list_filter = (
        "rank",
        "station",
        "is_active",
    )



@admin.register(Investigation)
class InvestigationAdmin(admin.ModelAdmin):

    list_display = (
        "fir",
        "officer",
        "criminal",
        "status",
        "investigation_date",
    )

    list_filter = (
        "status",
    )

    search_fields = (
        "fir__fir_number",
        "officer__full_name",
        "criminal__full_name",
    )



@admin.register(Evidence)
class EvidenceAdmin(admin.ModelAdmin):
    list_display = (
        "title",
        "investigation",
        "evidence_type",
        "collected_on",
    )

    search_fields = (
        "title",
    )

    list_filter = (
        "evidence_type",
    )
