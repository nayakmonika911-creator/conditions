from django.shortcuts import render

# Create your views here.
def ifblock(request):
    d={'name':'ashu','age':7}
    return render(request,'ifblock.html',d)

def ifelse(request):
    d={'name':'ashu','age':7}
    return render(request,'ifelse.html',d)


def ifelif(request):
    d={'name':'ashu','age':7}
    return render(request,'ifelif.html',d)

def nestedif(request):
    d={'name':'ashu','age':7}
    return render(request,'nestedif.html',d)