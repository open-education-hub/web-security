# SPDX-License-Identifier: BSD-3-Clause
from django.urls import path, re_path

from app.views import page, preview, report

urlpatterns = [
    path("", page, name="page"),
    re_path(r"^preview/(?P<player>[0-9a-f]{32})/$", preview, name="preview"),
    path("report/", report, name="report"),
]
