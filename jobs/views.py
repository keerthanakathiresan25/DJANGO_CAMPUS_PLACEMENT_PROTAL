from django.shortcuts import render

# Create your views here.
def jobspage(request):
    return render(request,"jobs.html")
