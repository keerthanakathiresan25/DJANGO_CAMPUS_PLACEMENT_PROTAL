from django.shortcuts import render

# Create your views here.
def companiespage(request):
    return render(request,'companies.html')