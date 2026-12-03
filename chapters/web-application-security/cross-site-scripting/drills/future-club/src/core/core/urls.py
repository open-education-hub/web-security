# SPDX-License-Identifier: BSD-3-Clause
from django.urls import path

from app.views import page, report

urlpatterns = [
    path("", page),
    path("report/", report),
]
