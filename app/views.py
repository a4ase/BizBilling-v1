from django.shortcuts import render

def index(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request,'index.html',{'saved_message':saved_message})

def dashboard(request):
    saved_message = request.session.pop('saved_message', None)
    return render(request,'dashboard.html',{'saved_message':saved_message})
