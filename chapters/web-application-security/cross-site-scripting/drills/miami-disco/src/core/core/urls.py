# SPDX-License-Identifier: BSD-3-Clause
from django.urls import path, re_path

from app.views import page, report, stored_list

urlpatterns = [
    path("", page, name="page"),
    re_path(r"^list/(?P<player>[0-9a-f]{32})/$", stored_list, name="list"),
    path("report/", report, name="report"),
]
