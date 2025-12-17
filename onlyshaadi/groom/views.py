from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'groom/home.html')

def create(request):
    return render(request, 'groom/create.html')

def delete(request):
    return render(request, 'grrom/delete.html')