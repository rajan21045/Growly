from django import forms

from accounts.models import Profile

from .models import Certification, Project, Skill


class ProfileForm(forms.ModelForm):
    first_name = forms.CharField(max_length=150, required=True)
    last_name = forms.CharField(max_length=150, required=False)

    class Meta:
        model = Profile
        fields = ["first_name", "last_name", "headline", "location", "bio", "is_open_to_work"]
        widgets = {
            "headline": forms.TextInput(attrs={"placeholder": "e.g. BCA student & Flutter developer"}),
            "location": forms.TextInput(attrs={"placeholder": "e.g. Gaidakot, Nepal"}),
            "bio": forms.Textarea(
                attrs={
                    "rows": 4,
                    "maxlength": 500,
                    "placeholder": "Tell people what you build, what you care about, and what you are learning.",
                }
            ),
            "is_open_to_work": forms.CheckboxInput(),
        }

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.user = user
        if user:
            self.fields["first_name"].initial = user.first_name
            self.fields["last_name"].initial = user.last_name

    def save(self, commit=True):
        profile = super().save(commit=False)
        if self.user is None:
            raise ValueError("A user is required to save a student profile.")

        self.user.first_name = self.cleaned_data["first_name"].strip()
        self.user.last_name = self.cleaned_data["last_name"].strip()
        if commit:
            self.user.save(update_fields=["first_name", "last_name"])
            profile.save()
        return profile


class SkillForm(forms.ModelForm):
    class Meta:
        model = Skill
        fields = ["name", "level"]
        widgets = {"name": forms.TextInput(attrs={"placeholder": "e.g. Python, PHP, MySQL"})}

    def __init__(self, *args, student=None, **kwargs):
        super().__init__(*args, **kwargs)
        self.student = student

    def clean_name(self):
        name = " ".join(self.cleaned_data["name"].split())
        if self.student and Skill.objects.filter(student=self.student, name__iexact=name).exists():
            raise forms.ValidationError("You have already added this skill.")
        return name


class ProjectForm(forms.ModelForm):
    description = forms.CharField(
        required=False,
        max_length=500,
        widget=forms.Textarea(attrs={"rows": 3, "maxlength": 500, "placeholder": "What does it do? What was your part?"}),
    )

    class Meta:
        model = Project
        fields = ["title", "description", "tech", "url", "image"]
        widgets = {
            "title": forms.TextInput(attrs={"placeholder": "e.g. WhisperWall"}),
            "tech": forms.TextInput(attrs={"placeholder": "PHP, MySQL, JavaScript"}),
            "url": forms.URLInput(attrs={"placeholder": "https://github.com/..."}),
            "image": forms.ClearableFileInput(attrs={"accept": "image/*"}),
        }


class CertificationForm(forms.ModelForm):
    class Meta:
        model = Certification
        fields = ["name", "issuer", "year", "url"]
        widgets = {
            "name": forms.TextInput(attrs={"placeholder": "e.g. Responsive Web Design"}),
            "issuer": forms.TextInput(attrs={"placeholder": "e.g. freeCodeCamp"}),
            "year": forms.NumberInput(attrs={"min": 1990, "max": 2100, "placeholder": "2026"}),
            "url": forms.URLInput(attrs={"placeholder": "https://..."}),
        }