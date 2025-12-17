from django.http import HttpResponse
from django.shortcuts import get_object_or_404, redirect, render
from .forms import StudentForm
from .models import Student

# Create your views here.

def index(request):
    return render(request,'index.html')

def create(request):
    studentform = StudentForm()
    if request.method=='POST':
        form = StudentForm(request.POST)   # no instance → new object
        if form.is_valid():
            form.save()   # creates a new Student record
            return redirect('display')
        else:
            return HttpResponse('Invalid Data')
        
    else:
        context={'studentform':studentform}
        return render(request,'create.html',context)
    
def display(request):
    students=Student.objects.all()
    context={'students':students}
    return render(request,'display.html',context)

def update(request,id): 
    student = get_object_or_404(Student, id=id)   # fetch existing object
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)  # bind with instance
        if form.is_valid():
            form.save()   # updates instead of creating new
            return redirect('display')  # redirect after success
    else:
        form = StudentForm(instance=student)  # pre-fill form with existing data
    return render(request, 'update.html', {'studentform': form})

def delete(request,id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    return redirect('display')