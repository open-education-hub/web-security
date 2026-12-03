from django import forms


class StoredForm(forms.Form):
    field = forms.CharField()
