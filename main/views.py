from django.shortcuts import render
from .models import Indexform,Indeximage
# Create your views here.

def index(request):
    Index = Indeximage.objects.first()
    if request.method == 'POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        subject=request.POST.get('subject')
        message=request.POST.get('message')
        Indexform.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message
        )
        return render(request, 'success.html')
    return render(request, 'index.html',{
        'Index': Index,
    })