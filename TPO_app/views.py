
from django.shortcuts import render, redirect
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required

from .forms import RegisterForm
from .models import StudentInfo, JobInfo, EventInfo, CompanyInfo


# Home page
def index(request):
    return render(request, 'includes/index.html')


# User Registration
def register_page(request):

    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'You are successfully registered. Please login.'
            )

            return redirect('/login/')

        else:
            messages.error(request, 'Please correct the errors below.')

    else:
        form = RegisterForm()

    return render(
        request,
        'registration/register.html',
        {'form': form}
    )


# User Login
def login_request(request):

    if request.method == 'POST':

        form = AuthenticationForm(
            request,
            data=request.POST
        )

        if form.is_valid():

            user = form.get_user()

            login(request, user)

            messages.success(
                request,
                f'Welcome {user.username}! You are now logged in.'
            )

            return redirect('/')

        else:
            messages.error(
                request,
                'Invalid username or password.'
            )

    else:
        form = AuthenticationForm()

    return render(
        request,
        'registration/login.html',
        {'form': form}
    )


# User Logout
def logout_request(request):

    logout(request)

    messages.info(request, 'Logged out successfully!')

    return redirect('/')


# Register Student
@login_required(login_url='/login/')
def register_student(request):

    return render(
        request,
        'TPO_app/register_student.html'
    )


# Submit Student Registration
def register_student_submit(request):

    if request.method == 'POST':

        name = request.POST['name']
        email = request.POST['email']
        phoneno = request.POST['phoneno']
        event = request.POST['event']

        Student_Info = StudentInfo(
            uname=name,
            email=email,
            phoneno=phoneno,
            event=event
        )

        Student_Info.save()

        messages.success(
            request,
            'You have successfully registered.'
        )

    return render(
        request,
        'TPO_app/register_student.html'
    )


# Companies Page
def companies(request):

    return render(
        request,
        'includes/company.html'
    )


# Register Job
@login_required(login_url='/login/')
def register_job(request):

    return render(
        request,
        'includes/register_job.html'
    )


# Submit Job Registration
def register_job_submit(request):

    if request.method == 'POST':

        name = request.POST['name']
        email = request.POST['email']
        phoneno = request.POST['phoneno']
        college = request.POST['college']
        graduation = request.POST['graduation']
        company = request.POST['company']
        profile = request.POST['profile']

        Job_Info = JobInfo(
            uname=name,
            email=email,
            phoneno=phoneno,
            college=college,
            graduation=graduation,
            company=company,
            profile=profile
        )

        Job_Info.save()

        messages.success(
            request,
            'Your Application is successfully sent.'
        )

    return render(
        request,
        'includes/register_job.html'
    )


# Upcoming Events
def upcoming_events(request):

    return render(
        request,
        'includes/upcoming_events.html'
    )


# Submit Upcoming Events
def upcoming_events_submit(request):

    if request.method == 'POST':

        eventname = request.POST['eventname']
        description = request.POST['description']
        eventdate = request.POST['eventdate']

        Event_Info = EventInfo(
            eventname=eventname,
            description=description,
            eventdate=eventdate
        )

        Event_Info.save()

        messages.success(
            request,
            'Your Event is successfully saved.'
        )

    return render(
        request,
        'includes/upcoming_events.html'
    )


# Add Company
def add_company(request):

    return render(
        request,
        'includes/add_company.html'
    )


# Submit Company
def add_company_submit(request):

    if request.method == 'POST':

        cname = request.POST['cname']
        role = request.POST['role']
        salary = request.POST['salary']

        Company_Info = CompanyInfo(
            cname=cname,
            role=role,
            salary=salary
        )

        Company_Info.save()

        messages.success(
            request,
            'Your Company is successfully saved.'
        )

    return render(
        request,
        'includes/add_company.html'
    )


# Statistics Page
def Statistics(request):

    return render(
        request,
        'includes/Statistics.html'
    )
