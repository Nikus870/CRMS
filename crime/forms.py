from django import forms
from .models import FIR, Criminal, PoliceOfficer, Investigation
from .models import Evidence

class FIRForm(forms.ModelForm):
    class Meta:
        model = FIR
        fields = [
            "fir_number",
            "complainant",
            "crime_type",
            "location",
            "description",
            "status",
        ]

        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
        }
        

class CriminalForm(forms.ModelForm):

    class Meta:
        model = Criminal

        fields = [
            "full_name",
            "alias",
            "age",
            "gender",
            "crime",
            "address",
            "phone",
            "status",
            "arrest_date",
        ]

        widgets = {
            "arrest_date": forms.DateInput(
                attrs={"type": "date"}
            ),
        }        



class PoliceOfficerForm(forms.ModelForm):

    class Meta:
        model = PoliceOfficer

        fields = [
            "full_name",
            "badge_number",
            "rank",
            "phone",
            "email",
            "station",
            "joined_on",
            "is_active",
        ]

        widgets = {
            "joined_on": forms.DateInput(
                attrs={"type": "date"}
            ),
        }



class InvestigationForm(forms.ModelForm):

    class Meta:
        model = Investigation

        fields = [
            "fir",
            "officer",
            "criminal",
            "investigation_date",
            "notes",
            "status",
        ]

        widgets = {
            "investigation_date": forms.DateInput(
                attrs={"type": "date"}
            ),
            "notes": forms.Textarea(
                attrs={"rows": 4}
            ),
        }




class EvidenceForm(forms.ModelForm):

    class Meta:
        model = Evidence

        fields = [
            "investigation",
            "title",
            "evidence_type",
            "description",
            "collected_on",
        ]

        widgets = {
            "description": forms.Textarea(attrs={"rows": 4}),
            "collected_on": forms.DateInput(attrs={"type": "date"}),
        }        




from django.contrib.auth.forms import UserCreationForm
from .models import User


class RegisterForm(UserCreationForm):

    class Meta:
        model = User
        fields = [
            "username",
            "email",
            "phone",
            "badge_number",
            "role",
            "password1",
            "password2",
        ]

