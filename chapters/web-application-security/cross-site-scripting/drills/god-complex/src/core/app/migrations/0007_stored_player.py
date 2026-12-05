# SPDX-License-Identifier: BSD-3-Clause
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("app", "0006_alter_stored_created_at"),
    ]

    operations = [
        migrations.AddField(
            model_name="stored",
            name="player",
            field=models.CharField(db_index=True, default="", max_length=32),
        ),
    ]
