
from django.shortcuts import render, redirect,get_object_or_404
from django.contrib import messages
# from .models import UploadFile
# from .forms import ResumeForm
from django.http import FileResponse


     

# def login_user(request):
#     if request.method=='POST':
#         username=request.POST.get('username','').strip()
#         password=request.POST.get('password','').strip()

#         if not username or not password:
#             messages.error(request,'both username and password are required')
#         else:
#             user=authenticate(request,username=username,password=password)
#             if user is not None:
#                 login(request,user)
#                 messages.success(request,f'welcom back{user.username}!')
#                 return redirect('home')
#             else:
#                 messages.error(request,'invalid username or password')

#     return render(request,'login.html') 
from django.shortcuts import render, redirect
from django.contrib import messages




def home(request):
    return render(request,'home.html')         



def home(request):
    return render(request,'home.html')

def report(request):
    return render(request,'report.html')
     
def upload2(request):
    files = UploadFile.objects.all()

    if request.method == "POST":
        form = ResumeForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('upload2')
    else:
        form = ResumeForm()

    return render(request, 'upload2.html', {'form': form, 'files': files})     

# def view_file(request, file_id):
#     file_obj = get_object_or_404(UploadFile, id=file_id)
#     file_path = file_obj.file.path
#     return FileResponse(open(file_path, 'rb'))

def about(request):
    return render(request,"about.html")

def contact(request):
    return render(request,"contact.html")

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from .models import UserProfile

from django.shortcuts import render, redirect
from django.contrib import messages
from django.contrib.auth.models import User
from .models import UserProfile

def signup(request):
    if request.method == "POST":
        first_name = request.POST.get("first_name")
        last_name = request.POST.get("last_name")
        email = request.POST.get("email")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")
        country = request.POST.get("country")    # ← Get country from form

        if password != confirm_password:
            messages.error(request, "Passwords do not match.")
            return redirect("signup")
        
        if User.objects.filter(username=email).exists():
            messages.error(request, "Email already registered.")
            return redirect("signup")

        # Create user
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name
        )

        # Create user profile WITH country field
        UserProfile.objects.create(
            user=user,
            country=country
        )

        messages.success(request, "Signup successful! Please login.")
        return redirect("signin")

    return render(request, "signup1.html")


from django.contrib.auth import authenticate, login

def signin(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(request,username=email, password=password)

        if user is not None:
            login(request, user)
            return redirect("home")
        else:
            messages.error(request, "Invalid email or password")

    return render(request, "login.html")

from django.shortcuts import render
from django.conf import settings

# from .forms import UploadForm
# from .models import UploadedFile, AnalysisResult
# from .utils.parser import extract_text_from_uploaded_file
# from .utils.scoring import score_resume_against_jd

# def analyze_view(request):
#     context = {}
#     if request.method == "POST":
#         form = UploadForm(request.POST, request.FILES)
#         if form.is_valid():
#             resume_file = form.cleaned_data["file"]                         # required
#             jd_file = form.cleaned_data.get("job_description_file")         # optional
#             jd_text_field = form.cleaned_data.get("job_description") or ""

#             # Extract resume text (read bytes -> parsing). We extract from the uploaded file object first.
#             resume_text = extract_text_from_uploaded_file(resume_file)

#             # Extract JD text: prefer file if present
#             jd_text_extracted = ""
#             if jd_file:
#                 jd_text_extracted = extract_text_from_uploaded_file(jd_file)

#             jd_text_to_use = jd_text_extracted.strip() or jd_text_field or ""

#             # compute score
#             score = score_resume_against_jd(resume_text or "", jd_text_to_use or "")

#             # Save uploaded resume to model (store file physically)
#             uf = UploadedFile.objects.create(file=resume_file, original_name=resume_file.name)

#             # Save analysis result
#             AnalysisResult.objects.create(uploaded_resume=uf, score=score, summary="")

#             # pass context to template (preserve original layout)
#             context.update({
#                 "form": UploadForm(),  # new empty form
#                 "score": score,
#                 "files": [uf],            # to keep your template logic {{ files }}
#                 "job_description": jd_text_to_use,
#                 "resume_text": resume_text,
#             })
#             return render(request, "upload.html", context)
#         else:
#             context["form"] = form
#     else:
#         context["form"] = UploadForm()
#     return render(request, "upload.html", context)



# from django.shortcuts import render
# from .forms import UploadForm
# from .utils.parser import extract_text_from_uploaded_file
# from .utils.scoring import score_resume_against_jd
# from .models import UploadedFile, AnalysisResult

# def analyze_view(request):
#     context = {}

#     if request.method == "POST":
#         form = UploadForm(request.POST, request.FILES)

#         if form.is_valid():

#             # Resume file (required)
#             resume_file = form.cleaned_data["file"]
#             resume_text = extract_text_from_uploaded_file(resume_file)

#             # Job description fields
#             jd_file = form.cleaned_data.get("job_description_file")
#             jd_text = form.cleaned_data.get("job_description") or ""

#             # PRIORITY: If JD file exists → use file text
#             if jd_file:
#                 jd_file_text = extract_text_from_uploaded_file(jd_file)
#                 job_description = jd_file_text.strip() or jd_text
#             else:
#                 job_description = jd_text

#             # Calculate score
#             score = score_resume_against_jd(resume_text, job_description)

#             # Save uploaded resume model
#             uf = UploadedFile.objects.create(file=resume_file)

#             # Save result
#             AnalysisResult.objects.create(
#                 uploaded_resume=uf,
#                 score=score,
#                 summary=""
#             )

#             # Return result to template
#             context.update({
#                 "score": score,
#                 "files": [uf],
#                 "job_description": job_description,
#             })

#             return render(request, "upload.html", context)

#         else:
#             context["form"] = form

#     else:
#         context["form"] = UploadForm()

#     return render(request, "upload.html", context)


from django.shortcuts import render
from .forms import UploadForm
from .utils.parser import extract_text_from_uploaded_file
from .utils.scoring import score_resume_against_jd   # BERT-based scoring
from .models import UploadedFile, AnalysisResult


# def analyze_view(request):
#     context = {}

#     if request.method == "POST":
#         form = UploadForm(request.POST, request.FILES)

#         if form.is_valid():

#             # Resume file (required)
#             resume_file = form.cleaned_data["file"]
#             resume_text = extract_text_from_uploaded_file(resume_file)

#             # Job description fields
#             jd_file = form.cleaned_data.get("job_description_file")
#             jd_text = form.cleaned_data.get("job_description") or ""

#             # PRIORITY: If JD file exists → use file text
#             if jd_file:
#                 jd_file_text = extract_text_from_uploaded_file(jd_file)
#                 job_description = jd_file_text.strip() or jd_text
#             else:
#                 job_description = jd_text

#             # BERT similarity score
#             score = score_resume_against_jd(resume_text, job_description)

#             # Save uploaded resume information
#             uf = UploadedFile.objects.create(file=resume_file)

#             # Save scoring result
#             AnalysisResult.objects.create(
#                 uploaded_resume=uf,
#                 score=score,
#                 summary=""
#             )

#             # Render output
#             context.update({
#                 "score": score,
#                 "files": [uf],
#                 "job_description": job_description,
#             })

#             return render(request, "upload.html", context)

#         else:
#             context["form"] = form

#     else:
#         context["form"] = UploadForm()

#     return render(request, "upload.html", context)
# views.py
from django.shortcuts import render
from .utils.scoring import shortlist_top_candidates

def shortlist_view(request):
    top_candidates = shortlist_top_candidates(limit=10, min_score=70)

    context = {
        "candidates": top_candidates
    }
    return render(request, "shortlist.html", context)

 

# from django.shortcuts import render
# from .forms import UploadForm
# from .utils.parser import extract_text_from_uploaded_file
# from .utils.scoring import score_resume_against_jd
# from .utils.name_extractor import extract_candidate_name   # NEW
# from .models import UploadedFile, AnalysisResult


# def analyze_view(request):
#     context = {}

#     if request.method == "POST":
#         form = UploadForm(request.POST, request.FILES)

#         if form.is_valid():

#             # Resume file (required)
#             resume_file = form.cleaned_data["file"]
#             resume_text = extract_text_from_uploaded_file(resume_file)

#             # Extract candidate name
#             candidate_name = extract_candidate_name(resume_text)   # NEW

#             # Job description fields
#             jd_file = form.cleaned_data.get("job_description_file")
#             jd_text = form.cleaned_data.get("job_description") or ""

#             if jd_file:
#                 jd_file_text = extract_text_from_uploaded_file(jd_file)
#                 job_description = jd_file_text.strip() or jd_text
#             else:
#                 job_description = jd_text

#             # BERT similarity score
#             score = score_resume_against_jd(resume_text, job_description)

#             # Save uploaded resume
#             uf = UploadedFile.objects.create(file=resume_file)

#             # Save scoring + name
#             AnalysisResult.objects.create(
#                 uploaded_resume=uf,
#                 candidate_name=candidate_name,   # NEW
#                 score=score,
#                 summary=""
#             )

#             # Render output
#             context.update({
#                 "score": score,
#                 "candidate_name": candidate_name,  # NEW
#                 "files": [uf],
#                 "job_description": job_description,
#             })

#             return render(request, "upload.html", context)

#         else:
#             context["form"] = form

#     else:
#         context["form"] = UploadForm()

#     return render(request, "upload.html", context)


from django.shortcuts import render
from .forms import UploadForm
from .utils.parser import extract_text_from_uploaded_file
from .utils.scoring import score_resume_against_jd
from .utils.name_extractor import extract_candidate_name
from .models import UploadedFile, AnalysisResult


def analyze_view(request):
    context = {}

    if request.method == "POST":
        form = UploadForm(request.POST, request.FILES)

        if form.is_valid():

            # Resume file
            resume_file = form.cleaned_data["file"]
            resume_text = extract_text_from_uploaded_file(resume_file)

            # Extract candidate name using BERT + fallbacks
            candidate_name = extract_candidate_name(resume_text, resume_file.name)

            # Job description: file or text
            jd_file = form.cleaned_data.get("job_description_file")
            jd_text = form.cleaned_data.get("job_description") or ""

            if jd_file:
                jd_file_text = extract_text_from_uploaded_file(jd_file)
                job_description = jd_file_text.strip() or jd_text
            else:
                job_description = jd_text

            # BERT similarity scoring
            score = score_resume_against_jd(resume_text, job_description)

            # Save uploaded resume
            uf = UploadedFile.objects.create(
                file=resume_file,
                original_name=resume_file.name
            )

            # Save result including candidate name
            AnalysisResult.objects.create(
                uploaded_resume=uf,
                candidate_name=candidate_name,
                score=score,
                summary=""
            )

            # Render context
            context.update({
                "score": score,
                "candidate_name": candidate_name,
                "files": [uf],
                "job_description": job_description,
            })

            return render(request, "upload.html", context)

        else:
            context["form"] = form

    else:
        context["form"] = UploadForm()

    return render(request, "upload.html", context)

def google_login(request):
    return redirect('social:begin',backend='google-oauth2')

from django.contrib.auth import logout
def logout_view(request):
    logout(request)
    return redirect('home')

from django.shortcuts import redirect, get_object_or_404
from .models import AnalysisResult

def delete_candidate(request, id):
    if request.method == "POST":
        candidate = get_object_or_404(AnalysisResult, id=id)
        candidate.delete()
    return redirect('shortlist')

