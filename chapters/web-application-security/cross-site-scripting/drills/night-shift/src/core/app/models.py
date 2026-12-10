# SPDX-License-Identifier: BSD-3-Clause
from django.db import models


class Collector(models.Model):
    collector_id = models.CharField(max_length=32, unique=True, db_index=True)
    created_at = models.DateTimeField(auto_now_add=True)


class Ticket(models.Model):
    collector = models.ForeignKey(
        Collector, on_delete=models.CASCADE, related_name="tickets"
    )
    name = models.CharField(max_length=100)
    content = models.TextField(max_length=4000)
    reviewed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)


class Capture(models.Model):
    collector = models.ForeignKey(
        Collector, on_delete=models.CASCADE, related_name="captures"
    )
    method = models.CharField(max_length=16)
    query = models.TextField(blank=True, default="")
    body = models.TextField(blank=True, default="")
    created_at = models.DateTimeField(auto_now_add=True)
