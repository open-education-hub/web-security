# SPDX-License-Identifier: BSD-3-Clause
from django.db import migrations, models


class Migration(migrations.Migration):
    dependencies = [
        ("app", "0004_alter_stored_stored"),
    ]

    operations = [
        migrations.AddField(
            model_name="stored",
            name="player",
            field=models.CharField(db_index=True, default="", max_length=32),
        ),
        migrations.AlterField(
            model_name="stored",
            name="created_at",
            field=models.DateTimeField(auto_now_add=True),
        ),
    ]
