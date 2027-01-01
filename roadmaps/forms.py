from django import forms

from .content import ROADMAP_CHOICES, ROADMAPS


class RoadmapSelectionForm(forms.Form):
    roadmap_key = forms.ChoiceField(choices=ROADMAP_CHOICES)


class StageCompletionForm(forms.Form):
    stage_key = forms.ChoiceField(choices=(), widget=forms.HiddenInput)
    completed = forms.BooleanField(required=False, widget=forms.HiddenInput)

    def __init__(self, *args, roadmap_key, **kwargs):
        super().__init__(*args, **kwargs)
        if roadmap_key not in ROADMAPS:
            raise ValueError(f"Unknown roadmap: {roadmap_key}")
        self.fields["stage_key"].choices = [
            (node["key"], node["topic"]) for node in ROADMAPS[roadmap_key]["nodes"]
        ]


class CertificationStartForm(forms.Form):
    certificate_name = forms.CharField(
        max_length=120,
        label="Name for your certificate",
        widget=forms.TextInput(attrs={"autocomplete": "name", "placeholder": "Your name as it should appear"}),
    )
    confirm_name = forms.BooleanField(
        label="I checked the spelling. This name will be locked if I pass.",
        required=True,
    )

    def clean_certificate_name(self):
        name = " ".join(self.cleaned_data["certificate_name"].split())
        if not name:
            raise forms.ValidationError("Enter the name you want printed on the certificate.")
        if len(name) < 2:
            raise forms.ValidationError("Enter at least two characters for your certificate name.")
        return name
