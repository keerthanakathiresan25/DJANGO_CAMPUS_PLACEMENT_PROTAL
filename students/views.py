from django.shortcuts import render
context = {
    "name" : " Keerthu",
    "age" : 20,
    "address" : "pollachi"
}
# Create your views here.
def studentdetailspage(request):
    return render(request,"studentdetails.html",context)
