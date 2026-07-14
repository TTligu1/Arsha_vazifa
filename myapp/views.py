from django.shortcuts import render

def index(request):
    return render(request, "myapp/index.html")

def portfolio_details(request):
    return render(request, "myapp/portfolio-details.html")
