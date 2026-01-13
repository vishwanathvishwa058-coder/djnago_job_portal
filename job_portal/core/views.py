from django.shortcuts import render, get_object_or_404, redirect
from .models import Job, Application
from django.core.files.storage import FileSystemStorage

def job_list(request):
    jobs = Job.objects.all().order_by('-posted_date')
    return render(request, 'core/job_list.html', {'jobs': jobs})

def apply_job(request, job_id):
    job = get_object_or_404(Job, pk=job_id)
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        resume = request.FILES['resume']
        
        # Save to DB
        Application.objects.create(job=job, applicant_name=name, email=email, resume=resume)
        return render(request, 'core/success.html', {'job': job})
        
    return render(request, 'core/apply_form.html', {'job': job})
