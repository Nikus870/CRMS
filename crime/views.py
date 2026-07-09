
import json
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q,Count

from .forms import (
    FIRForm,
    CriminalForm,
    PoliceOfficerForm,
    InvestigationForm,
    EvidenceForm,
    RegisterForm,
)

from .models import (
    FIR,
    Criminal,
    PoliceOfficer,
    Investigation,
    Evidence,
)

# ==========================================
# Landing / Authentication
# ==========================================

def landing(request):
    return render(request, "landing.html")


def login_view(request):

    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password,
        )

        if user:
            login(request, user)
            return redirect("dashboard")

        return render(
            request,
            "login.html",
            {
                "error": "Invalid username or password."
            },
        )

    return render(request, "login.html")


def register_view(request):

    form = RegisterForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            form.save()
            return redirect("login")

    return render(
        request,
        "register.html",
        {
            "form": form,
        },
    )




@login_required(login_url="login")
def reports(request):

    context = {
        "total_firs": FIR.objects.count(),
        "total_criminals": Criminal.objects.count(),
        "total_officers": PoliceOfficer.objects.count(),
        "total_investigations": Investigation.objects.count(),
        "total_evidence": Evidence.objects.count(),

        "pending_firs": FIR.objects.filter(status="Pending").count(),
        "solved_firs": FIR.objects.filter(status="Solved").count(),

        "wanted_criminals": Criminal.objects.filter(status="Wanted").count(),
        "arrested_criminals": Criminal.objects.filter(status="Arrested").count(),
    }

    return render(
        request,
        "reports/reports.html",
        context,
    )



def logout_view(request):

    if request.method == "POST":
        logout(request)

    return redirect("landing")


# ==========================================
# Dashboard
# ==========================================
@login_required(login_url="login")
def dashboard(request):

    # ===========================
    # Dashboard Statistics
    # ===========================

    total_firs = FIR.objects.count()
    total_criminals = Criminal.objects.count()
    total_officers = PoliceOfficer.objects.count()
    total_investigations = Investigation.objects.count()
    total_evidence = Evidence.objects.count()

    # ===========================
    # Investigation Status
    # ===========================

    active_cases = Investigation.objects.filter(
        status="In Progress"
    ).count()

    completed_cases = Investigation.objects.filter(
        status="Completed"
    ).count()

    pending_cases = Investigation.objects.filter(
        status="Pending"
    ).count()

    # ===========================
    # Recent Records
    # ===========================

    recent_firs = FIR.objects.order_by("-created_at")[:5]

    recent_investigations = Investigation.objects.order_by(
        "-created_at"
    )[:5]

    recent_evidence = Evidence.objects.order_by(
        "-created_at"
    )[:5]

    # ===========================
    # Charts
    # ===========================

    crime_chart = FIR.objects.values(
        "crime_type"
    ).annotate(
        total=Count("id")
    )

    crime_labels = [
        item["crime_type"]
        for item in crime_chart
    ]

    crime_data = [
        item["total"]
        for item in crime_chart
    ]

    status_labels = [
        "Pending",
        "In Progress",
        "Completed",
    ]

    status_data = [
        pending_cases,
        active_cases,
        completed_cases,
    ]

    criminal_chart = Criminal.objects.values(
        "status"
    ).annotate(
        total=Count("id")
    )

    criminal_labels = [
        item["status"]
        for item in criminal_chart
    ]

    criminal_data = [
        item["total"]
        for item in criminal_chart
    ]
    

    # FIR Status Chart
    fir_status = FIR.objects.values("status").annotate(
        total=Count("status")
    )

    fir_labels = [item["status"] for item in fir_status]
    fir_data = [item["total"] for item in fir_status]

    # Investigation Status Chart
    investigation_status = Investigation.objects.values("status").annotate(
        total=Count("status")
    )

    investigation_labels = [
        item["status"] for item in investigation_status
    ]

    investigation_data = [
    item["total"] for item in investigation_status
    ] 
    context = {

        # Cards
        "total_firs": total_firs,
        "total_criminals": total_criminals,
        "total_officers": total_officers,
        "total_investigations": total_investigations,
        "total_evidence": total_evidence,

        "active_cases": active_cases,
        "completed_cases": completed_cases,
        "pending_cases": pending_cases,

        # Recent Data
        "recent_firs": recent_firs,
        "recent_investigations": recent_investigations,
        "recent_evidence": recent_evidence,

        # Charts
        "crime_labels": json.dumps(crime_labels),
        "crime_data": json.dumps(crime_data),

        "fir_labels": json.dumps(fir_labels),
        "fir_data": json.dumps(fir_data),

        "investigation_labels": json.dumps(investigation_labels),
        "investigation_data": json.dumps(investigation_data),

        "status_labels": json.dumps(status_labels),
        "status_data": json.dumps(status_data),

        "criminal_labels": json.dumps(criminal_labels),
        "criminal_data": json.dumps(criminal_data),
    }

    return render(
        request,
        "dashboard/dashboard.html",
        context,
    )



@login_required(login_url="login")
def fir_list(request):

    search = request.GET.get("search", "").strip()

    firs = FIR.objects.all().order_by("-created_at")

    if search:
        firs = firs.filter(
            Q(fir_number__icontains=search) |
            Q(complainant__icontains=search)
        )

    paginator = Paginator(firs, 5)

    page_obj = paginator.get_page(
        request.GET.get("page")
    )

    context = {
        "page_obj": page_obj,
        "search": search,
    }

    return render(
        request,
        "fir/fir_list.html",
        context,
    )


@login_required(login_url="login")
def add_fir(request):

    form = FIRForm(
        request.POST or None
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("fir_list")

    return render(
        request,
        "fir/add_fir.html",
        {
            "form": form,
        },
    )


@login_required(login_url="login")
def edit_fir(request, pk):

    fir = get_object_or_404(FIR, pk=pk)

    form = FIRForm(
        request.POST or None,
        instance=fir,
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("fir_list")

    return render(
        request,
        "fir/edit_fir.html",
        {
            "form": form,
            "fir": fir,
        },
    )


@login_required(login_url="login")
def delete_fir(request, pk):

    fir = get_object_or_404(FIR, pk=pk)

    if request.method == "POST":
        fir.delete()
        return redirect("fir_list")

    return render(
        request,
        "fir/delete_fir.html",
        {
            "fir": fir,
        },
    )


# ==========================================
# Criminal
# ==========================================

@login_required(login_url="login")
def criminal_list(request):

    search = request.GET.get("search", "").strip()
    status = request.GET.get("status", "").strip()

    criminals = Criminal.objects.all().order_by("-created_at")

    if search:
        criminals = criminals.filter(
            Q(full_name__icontains=search) |
            Q(alias__icontains=search) |
            Q(crime__icontains=search)
        )

    if status:
        criminals = criminals.filter(status=status)

    paginator = Paginator(criminals, 10)
    page = request.GET.get("page")
    criminals = paginator.get_page(page)

    return render(
        request,
        "criminal/criminal_list.html",
        {
            "criminals": criminals,
            "search": search,
            "status": status,
        },
    )


@login_required(login_url="login")
def add_criminal(request):

    form = CriminalForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("criminal_list")

    return render(
        request,
        "criminal/add_criminal.html",
        {
            "form": form,
        },
    )


@login_required(login_url="login")
def edit_criminal(request, pk):

    criminal = get_object_or_404(Criminal, pk=pk)

    form = CriminalForm(
        request.POST or None,
        instance=criminal,
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("criminal_list")

    return render(
        request,
        "criminal/edit_criminal.html",
        {
            "form": form,
            "criminal": criminal,
        },
    )


@login_required(login_url="login")
def delete_criminal(request, pk):

    criminal = get_object_or_404(Criminal, pk=pk)

    if request.method == "POST":
        criminal.delete()
        return redirect("criminal_list")

    return render(
        request,
        "criminal/delete_criminal.html",
        {
            "criminal": criminal,
        },
    )


# ==========================================
# Police Officers
# ==========================================

@login_required(login_url="login")
def officer_list(request):

    search = request.GET.get("search", "").strip()

    officers = PoliceOfficer.objects.all().order_by("-created_at")

    if search:
        officers = officers.filter(
            Q(full_name__icontains=search) |
            Q(rank__icontains=search) |
            Q(station__icontains=search)
        )

    paginator = Paginator(officers, 10)
    page = request.GET.get("page")
    officers = paginator.get_page(page)

    return render(
        request,
        "officer/officer_list.html",
        {
            "officers": officers,
            "search": search,
        },
    )


@login_required(login_url="login")
def add_officer(request):

    form = PoliceOfficerForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("officer_list")

    return render(
        request,
        "officer/add_officer.html",
        {
            "form": form,
        },
    )


@login_required(login_url="login")
def edit_officer(request, pk):

    officer = get_object_or_404(PoliceOfficer, pk=pk)

    form = PoliceOfficerForm(
        request.POST or None,
        instance=officer,
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("officer_list")

    return render(
        request,
        "officer/edit_officer.html",
        {
            "form": form,
            "officer": officer,
        },
    )


@login_required(login_url="login")
def delete_officer(request, pk):

    officer = get_object_or_404(PoliceOfficer, pk=pk)

    if request.method == "POST":
        officer.delete()
        return redirect("officer_list")

    return render(
        request,
        "officer/delete_officer.html",
        {
            "officer": officer,
        },
    )


# ==========================================
# Investigations
# ==========================================

@login_required(login_url="login")
def investigation_list(request):

    search = request.GET.get("search", "").strip()
    status = request.GET.get("status", "").strip()

    investigations = Investigation.objects.select_related(
        "fir",
        "officer",
        "criminal"
    ).order_by("-created_at")

    if search:
        investigations = investigations.filter(
            Q(fir__fir_number__icontains=search) |
            Q(criminal__full_name__icontains=search) |
            Q(officer__full_name__icontains=search)
        )

    if status:
        investigations = investigations.filter(status=status)

    paginator = Paginator(investigations, 10)
    page = request.GET.get("page")
    investigations = paginator.get_page(page)

    return render(
        request,
        "investigation/investigation_list.html",
        {
            "investigations": investigations,
            "search": search,
            "status": status,
        },
    )



@login_required(login_url="login")
def add_investigation(request):

    form = InvestigationForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("investigation_list")

    return render(
        request,
        "investigation/add_investigation.html",
        {
            "form": form,
        },
    )


@login_required(login_url="login")
def edit_investigation(request, pk):

    investigation = get_object_or_404(
        Investigation,
        pk=pk,
    )

    form = InvestigationForm(
        request.POST or None,
        instance=investigation,
    )

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("investigation_list")

    return render(
        request,
        "investigation/edit_investigation.html",
        {
            "form": form,
            "investigation": investigation,
        },
    )


@login_required(login_url="login")
def delete_investigation(request, pk):

    investigation = get_object_or_404(
        Investigation,
        pk=pk,
    )

    if request.method == "POST":
        investigation.delete()
        return redirect("investigation_list")

    return render(
        request,
        "investigation/delete_investigation.html",
        {
            "investigation": investigation,
        },
    )


@login_required(login_url="login")
def evidence_list(request):

    search = request.GET.get("search", "").strip()

    evidence = Evidence.objects.select_related(
        "investigation"
    ).order_by("-created_at")

    if search:
        evidence = evidence.filter(
            Q(title__icontains=search) |
            Q(description__icontains=search)
        )

    paginator = Paginator(evidence, 10)
    page = request.GET.get("page")
    evidence = paginator.get_page(page)

    return render(
        request,
        "evidence/evidence_list.html",
        {
            "evidence": evidence,
            "search": search,
        },
    )



@login_required(login_url="login")
def add_evidence(request):

    form = EvidenceForm(request.POST or None)

    if request.method == "POST" and form.is_valid():
        form.save()
        return redirect("evidence_list")

    return render(
        request,
        "evidence/add_evidence.html",
        {
            "form": form,
        },
    )


@login_required(login_url="login")
def edit_evidence(request, pk):

    evidence = get_object_or_404(Evidence, pk=pk)

    form = EvidenceForm(
    request.POST or None,
    instance=evidence,
)

    if request.method == "POST" and form.is_valid():
        form.save()
  

    return render(
        request,
        "evidence/edit_evidence.html",
        {
            "form": form,
            "evidence": evidence,
        },
    )


@login_required(login_url="login")
def delete_evidence(request, pk):

    evidence = get_object_or_404(Evidence, pk=pk)

    if request.method == "POST":
        evidence.delete()
        return redirect("evidence_list")

    return render(
        request,
        "evidence/delete_evidence.html",
        {
            "evidence": evidence,
        },
    )


