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
