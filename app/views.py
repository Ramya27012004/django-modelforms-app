from django.shortcuts import render

# Create your views here.
from app.models import *
from app.forms import *
from django .http import HttpResponse
def insert_topicmf(request):
    EQTMFO=TopicMF()
    d={'EQTMFO':EQTMFO}
    if request.method=='POST':
        TMFDO=TopicMF(request.POST)
        if TMFDO.is_valid():
            TMFDO.save()
            return HttpResponse('data created')
        else:
            return HttpResponse('Invalid')
    return render(request,'insert_topicmf.html',d)

def insert_wepagemf(request):
    EQWMFO=WebpageMF()
    d={'EQWMFO':EQWMFO}
    if request.method=='POST':
        WMFDO=WebpageMF(request.POST)
        if WMFDO.is_valid():
            WMFDO.save()
            return HttpResponse('created')
        else:
            return HttpResponse('invalid')
    return render(request,'insert_wepagemf.html',d)

def insert_AccessRecordMF(request):
    EQACMFO=AccessRecordMF()
    d={'EQACMFO':EQACMFO}
    if request.method=='POST':
        ACMFDO=AccessRecordMF()
        if ACMFDO.is_valid():
            ACMFDO.save()
            return HttpResponse('created')
        else:
            return HttpResponse('invaild')
    return render(request,'insert_AccessRecordMF.html',d)