# SPDX-License-Identifier: BSD-3-Clause
from django import forms


class TicketForm(forms.Form):
    name = forms.CharField(max_length=100, required=True)
    content = forms.CharField(
        max_length=4000,
        required=True,
        widget=forms.Textarea(attrs={"rows": 5}),
    )
