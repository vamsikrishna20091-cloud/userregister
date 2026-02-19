from django.shortcuts import render
from django.http import HttpResponse
from app.models import *
from django.core.mail import send_mail

# Create your views here.
from app.forms import *

def registration(request):
    EUMFO=UserMF()
    EPMFO=profileMF()
    d={'EUMFO':EUMFO,'EPMFO':EPMFO}
    
    if request.method=='POST' and request.FILES:
        NMUMFDO=UserMF(request.POST)
        NMPMFDO=profileMF(request.POST,request.FILES)
        
        if NMUMFDO.is_valid() and NMPMFDO.is_valid():
            MUMFDO=NMUMFDO.save(commit=False)
            PW=NMUMFDO.cleaned_data['password']
            MUMFDO.set_password(PW)
            MUMFDO.save()
            MPMFDO=NMPMFDO.save(commit=False)
            MPMFDO.username=MUMFDO
            MPMFDO.save()
            
            send_mail('registration',
                      'reg is Success',
                      'vamsikrishna20091@gmail.com',
                      [MUMFDO.email],
                      fail_silently=False)
            
            return HttpResponse('registration successfull')
        else:
            return HttpResponse('invalid')
            
    return render(request,'registration.html',d)



