# SPDX-License-Identifier: BSD-3-Clause
from app import views
from django.urls import path

urlpatterns = [
    path("", views.index, name="index"),
    path("admin/", views.admin_dashboard, name="admin_dashboard"),
    path("admin/tickets/<int:ticket_id>/", views.admin_ticket, name="admin_ticket"),
    path("c/<str:collector_id>", views.collector_receive, name="collector_receive"),
    path(
        "c/<str:collector_id>/", views.collector_receive, name="collector_receive_slash"
    ),
    path("c/<str:collector_id>/view", views.collector_view, name="collector_view"),
    path(
        "c/<str:collector_id>/view/", views.collector_view, name="collector_view_slash"
    ),
]
