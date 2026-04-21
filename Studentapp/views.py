from django.shortcuts import render, redirect,get_object_or_404

from .forms import StudentForm,UserRegistrationForm
from .models import Student
from django.contrib.auth import login,authenticate,logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages

# Public pages
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

def contact(request):
    return render(request, 'contact.html')


def userregister(request):
    form = UserRegistrationForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            user = form.save()

           
            login(request, user)

            return redirect('liststudent')   

    return render(request, 'userregister.html', {'form': form})

def userlogin(request):
    if request.method == "POST":
        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('liststudent')
        else:
            messages.error(request, "Invalid username or password")
            return redirect('login')   
    return render(request, 'login.html')
    

@login_required
def addstudent(request):
    if request.method=='POST':
        form=StudentForm(request.POST)
        print(form)
        if form.is_valid():
            form.save()
            return redirect('liststudent')

    else:
        form=StudentForm
    return render(request,'add_student.html',{'form':form})

@login_required
def liststudent(request):
    
    student=Student.objects.all
    return render(request,'studentlist.html',{'students':student})


@login_required
def studentedit(request,id):
  
    student=get_object_or_404(Student,id=id)
    form=StudentForm(request.POST or None,instance=student)
    if form.is_valid():
        form.save()
        return redirect('liststudent')
    return render(request,'studentupdate.html',{'form':form})


@login_required
def deletestudent(request,id):
    student=get_object_or_404(Student,id=id)
    if request.method=="POST":
        student.delete()
        return redirect('liststudent')
    return render(request,'studentdelete.html',{"student":student})


def userlogout(request):
    logout(request)
    return redirect('login')