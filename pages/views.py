from django.shortcuts import render
from django.http import HttpResponse;
# Create your views here.

# def home_page_view(request):
 #   return HttpResponse("hello world!")


 def home_page_view(request):
    return render(request, "pages/home.html")