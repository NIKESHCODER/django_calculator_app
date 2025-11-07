from django.shortcuts import render
from django.http import HttpResponse

def myHome(request):
    #return HttpResponse("welcome to home page")
    return render (request,'EMS/home.html')
# Create your views here.

def myAbout(request):
    #return HttpResponse("welcome to home page")
    return render (request,'EMS/about.html')
def mydtl(request):
    #return HttpResponse("welcome to home page")
    return render (request,'EMS/dtl.html')
def Mycalc(request):
    a=int(request.POST.get("a",0))
    b=int(request.POST.get("b",0))
    if request.method=="GET":
        return render(request,'EMS/calc.html')
    elif request.method=="POST":
        if 'bsum' in request.POST:
            res=a+b
        elif 'bsub' in request.POST:
            res=a-b
        elif 'bmul' in request.POST:
            res=a*b
        elif 'bdiv' in request.POST:
            res=a/b
        elif 'brem' in request.POST:
            res=a%b
        res={"a":a,"b":b,"res":res}
        return render(request,'EMS/calc.html',context=res)

