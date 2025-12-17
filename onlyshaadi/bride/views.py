from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'bride/home.html')

def create(request):
    return render(request, 'bride/create.html')

def delete(request):
    return render(request, 'bride/delete.html')