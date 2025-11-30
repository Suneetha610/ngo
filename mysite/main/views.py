from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.files.storage import FileSystemStorage
from .models import ContactMessage   # IMPORT MODEL


# -------------------------
# BASIC PAGES
# -------------------------

def home(request):
    return render(request, 'main/home.html')


def about(request):
    return render(request, 'main/about.html')


def projects(request):
    return render(request, 'main/projects.html')


def donate(request):
    return render(request, 'main/donate.html')


# -------------------------
# CONTACT FORM (SAVE TO DB)
# -------------------------

def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        phone = request.POST.get("phone")
        subject = request.POST.get("subject")
        message = request.POST.get("message")

        # SAVE IN DATABASE
        ContactMessage.objects.create(
            name=name,
            email=email,
            phone=phone,
            subject=subject,
            message=message
        )

        messages.success(request, "Your message has been sent successfully!")
        return redirect('main:thankyou')   # Redirect to thankyou page

    return render(request, 'main/contact.html')


# -------------------------
# NEW PROGRAM PAGES
# -------------------------

def education(request):
    return render(request, 'main/education.html')


def kitchen(request):
    return render(request, 'main/kitchen.html')


def women(request):
    return render(request, 'main/women.html')


# -------------------------
# INTERNSHIP APPLICATION
# -------------------------

def internship(request):
    if request.method == "POST":
        name = request.POST.get("name")
        phone = request.POST.get("phone")
        email = request.POST.get("email")
        resume = request.FILES.get("resume")

        # Save uploaded file
        resume_url = None
        if resume:
            fs = FileSystemStorage()
            filename = fs.save(resume.name, resume)
            resume_url = fs.url(filename)

        messages.success(request, "Your internship application has been submitted!")
        return redirect('main:thankyou')   # Redirect to same Thank You page

    return render(request, 'main/internship.html')


# -------------------------
# UNIVERSAL THANK YOU PAGE
# -------------------------

def thankyou(request):
    return render(request, 'main/thankyou.html')
