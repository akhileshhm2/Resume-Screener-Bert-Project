from django.db import models


    
# class ImgUpload(models.Model):
#     title=models.CharField(max_length=100)
#     photos=models.ImageField(upload_to='pictures/')

#     def __str__(self):
#         return self.title  
# 
# from django.db import models

# class UploadFile(models.Model):
#     file = models.FileField(upload_to='uploads/')
#     uploaded_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return self.file.name


from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    country = models.CharField(max_length=100, blank=True, null=True)

    # Add more custom fields easily:
    # phone = models.CharField(max_length=15, blank=True, null=True)
    # address = models.TextField(blank=True, null=True)
    # date_of_birth = models.DateField(blank=True, null=True)

    def __str__(self):
        return self.user.email

from django.db import models

class UploadedFile(models.Model):
    file = models.FileField(upload_to='uploads/%Y/%m/%d/')
    original_name = models.CharField(max_length=512, blank=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.original_name or self.file.name

# class AnalysisResult(models.Model):
#     uploaded_resume = models.ForeignKey(UploadedFile, on_delete=models.CASCADE, related_name='results')
#     score = models.FloatField(null=True, blank=True)
#     summary = models.TextField(blank=True)
#     created_at = models.DateTimeField(auto_now_add=True)

#     def __str__(self):
#         return f"Result {self.id} - {self.score}"
class AnalysisResult(models.Model):
    uploaded_resume = models.ForeignKey(UploadedFile, on_delete=models.CASCADE, related_name='results')
    candidate_name = models.CharField(max_length=255, blank=True, null=True)   # ADD THIS
    score = models.FloatField(null=True, blank=True)
    summary = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.candidate_name or 'Unknown'} - {self.score}"
