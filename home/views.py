from django.http import HttpResponse
from django.shortcuts import render, redirect
from home.models import Contact
from datetime import datetime
# Create your views here.
def home(request):
    context = {
        "variable":" saksham kulshrestha"
    }
    # return HttpResponse("this is home page")
    return render(request,'index.html',context)


def  about(request):
    return render(request,'about.html')


def contact(request):
    if request.method == "POST":
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')
        phone = request.POST.get('phone')
        contact = Contact(name=name, email=email, message=message, phone=phone, date=datetime.today())
        contact.save()
        print(name, email, message)
        return redirect('contact')
    return render(request, 'contact.html')

