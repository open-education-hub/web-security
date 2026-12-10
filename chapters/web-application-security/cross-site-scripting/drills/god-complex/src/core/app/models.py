# SPDX-License-Identifier: BSD-3-Clause
from django.db import models


class Stored(models.Model):
    player = models.CharField(max_length=32, default="", db_index=True)
    stored = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
