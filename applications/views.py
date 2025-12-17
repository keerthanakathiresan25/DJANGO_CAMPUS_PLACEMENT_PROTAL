from django.shortcuts import render

# Create your views here.
def applicationspage(request):
    return render(request,"applications.html")