from django.shortcuts import render

from  django.http import HttpResponse

def test_new(request):
    # Your view code here
    return HttpResponse("<h1> this is for test </h1>")
