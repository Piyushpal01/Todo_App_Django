from django.shortcuts import render,redirect
from .models import Task
from .forms import Taskform
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

# Create your views here.
def index(request):
    return render(request, 'index.html')

@login_required(login_url='/login/')
def all_tasks(request):
    ''' Instead of showing all the tasks , i have filtered it on the basis of user , so if user already exists then it will show the pre-existed task, but if user is newly registered then he will see no tasks.'''
    user = request.user

    queryset = Task.objects.filter(user=user)
    # Search functionality
    if request.GET.get('search'):
        queryset = queryset.filter(title__icontains=request.GET.get('search'))
    return render(request, 'all_tasks.html',{'tasks':queryset,'search':request.GET.get('search')})

# This view can show results in another route.
# def search_task(request):
#     queryset = Task.objects.all()
#     search_query = request.GET.get('search')
#     if search_query:
#         search_results = queryset.filter(title__icontains=search_query)
#     else:
#         search_results = queryset
#     return render(request, 'search_results.html', {'search_results':search_results})

@login_required
def create_task(request):
    if request.method == "POST":
        # getting data for each input field . (way to pass data from frontend to backend)
        task_title = request.POST.get('title')
        task_category = request.POST.get('category')
        task_description = request.POST.get('description')
        
        # creating objects in our Task model
        Task.objects.create(
            title = task_title, #left variables are those which we used in fields in models
            category = task_category,
            description = task_description,
            user = request.user,
        )
        return redirect('all_tasks')
    
    # to show the objects that we createed in task model on frontend we stored in queryset var and pass it as dic.
    queryset = Task.objects.all()
    return render(request, 'create_task.html', {'task':queryset})

@login_required
def delete_all_tasks(request):
    if request.method == "POST":
        queryset = Task.objects.all()
        queryset.delete()
        return redirect("all_tasks")
    return render(request, 'delete_all_tasks.html')

@login_required
def delete_task(request, id):
    queryset = Task.objects.get(id=id)
    queryset.delete()
    return redirect('all_tasks')          

@login_required
def edit_task(request, id):
    queryset = Task.objects.get(id=id)
    if request.method == "POST":
        task_title = request.POST.get('title')
        task_category = request.POST.get('category')
        task_description = request.POST.get('description')

        queryset.title = task_title
        queryset.category = task_category
        queryset.description = task_description

        queryset.save()
        return redirect('all_tasks')
    # since we are storing every objects in queryset, therefore to show preedited value on frontend we need to pass the queryset dictionary and we use queryset. methods to get preedited value in input fields
    return render(request, 'edit_task.html',{'queryset':queryset})

@login_required
def search_task(request):
     search_results = []
     search_query = request.GET.get('search')
     if search_query:
         search_results = Task.objects.filter(title__icontains=search_query)
     return render(request, 'search_results.html', {'search':search_query, 'search_results':search_results})

# Authentication & Autherization
''' django already have fields in user model such as fist_name, last_name, username... to get them give name same as the user models field, for eg:- give first_name not firstname to name attribute in forms.
Refer to this url => https://docs.djangoproject.com/en/5.1/ref/contrib/auth/ '''

def register_view(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        user = User.objects.filter(username=username)
        if user.exists():
            messages.error(request, 'Username already exists!')
            return redirect('register')

        # Validate whether pass1==pass2 or not, and whether they are filled ot not.
        if (not password1 or not password2) or (password1 != password2):
            messages.error(request, 'Verify your password again!')
            return redirect('register')
        
        try:
            user = User.objects.create(
                first_name=first_name,
                last_name=last_name,
                username=username,
                email=email,
                )
            user.set_password(password1)
            user.save()

            messages.success(request, 'Registration successfull! you can login now.')
            return redirect('register')
        except Exception as e:
            return redirect('register')
        
    else:
        return render(request, 'registration/register.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        # Check if username exists or not
        if not User.objects.filter(username=username).exists():
            messages.error(request, 'Invalid username!')
            return redirect('login')
        
        # Check if password is correct or not, for that we have to use authenticate method as pass stored in hash.
        # If the password for that particular username is correct then it returns object of that user otherwise it returns none
        user = authenticate(username=username, password=password)
        if user is None:
            messages.error(request, 'Invalid password!')
            return redirect('login')
        else:
            # If usr obj is returned then we have to save in session so usr do not have to login again and again.
            login(request, user) # login method saves the session.
            return redirect('all_tasks')

    return render(request, 'registration/login.html')

def logout_view(request):
    # logout the session request
    logout(request)
    messages.info(request, 'You have been logged out. Please log in to continue.')
    return redirect('login')