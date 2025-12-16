# from django import forms
# from .models import UploadFile

# from django import forms
# from .models import UploadFile

# # class ResumeForm(forms.ModelForm):
# #     class Meta:
# #         model = UploadFile
# #         fields = ['file']

from django import forms

class UploadForm(forms.Form):
    file = forms.FileField(label="Resume file", required=True)
    job_description_file = forms.FileField(label="Job description file", required=False)
    job_description = forms.CharField(widget=forms.Textarea, required=False)
