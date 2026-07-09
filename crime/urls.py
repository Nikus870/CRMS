from django.urls import path
from . import views

urlpatterns = [
    path("", views.landing, name="landing"),
    path("login/", views.login_view, name="login"),
    path("register/", views.register_view, name="register"),
    path("dashboard/", views.dashboard, name="dashboard"),


    path("fir/", views.fir_list, name="fir_list"),
    path("fir/add/", views.add_fir, name="add_fir"),
    path("fir/edit/<int:pk>/", views.edit_fir, name="edit_fir"),
    path("fir/delete/<int:pk>/", views.delete_fir, name="delete_fir"),


    path("criminal/", views.criminal_list, name="criminal_list"),
    path("criminal/add/", views.add_criminal, name="add_criminal"),
    path("criminal/edit/<int:pk>/", views.edit_criminal, name="edit_criminal"),
    path("criminal/delete/<int:pk>/", views.delete_criminal, name="delete_criminal"),


    # crminal routes

    path("officers/", views.officer_list, name="officer_list"),
    path("officers/add/", views.add_officer, name="add_officer"),
    path("officers/edit/<int:pk>/", views.edit_officer, name="edit_officer"),
    path("officers/delete/<int:pk>/", views.delete_officer, name="delete_officer"),




    #evidence

    path("evidence/", views.evidence_list, name="evidence_list"),
    path("evidence/add/", views.add_evidence, name="add_evidence"),
    path("evidence/edit/<int:pk>/", views.edit_evidence, name="edit_evidence"),
    path("evidence/delete/<int:pk>/", views.delete_evidence, name="delete_evidence"),


    #reports
    path("reports/", views.reports, name="reports"),

    path(
        "investigation/",
        views.investigation_list,
        name="investigation_list"
    ),

    path(
        "investigation/add/",
        views.add_investigation,
        name="add_investigation"
    ),

    path(
        "investigation/edit/<int:pk>/",
        views.edit_investigation,
        name="edit_investigation"
    ),

    path(
        "investigation/delete/<int:pk>/",
        views.delete_investigation,
        name="delete_investigation"
    ),

    

    path(
    "reports/",
    views.reports,
    name="reports",
),


    path("logout/", views.logout_view, name="logout"),
]