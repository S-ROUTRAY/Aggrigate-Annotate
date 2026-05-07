from django.shortcuts import render
from app.models import *
from django.db.models.functions import Length
from django.db.models import Aggregate,Max,Min,Avg,Sum,Count,Q
# Create your views here.

def aggregate(request):
    # print(Emp.objects.aggregate(Avg('sal')))
    # print(Emp.objects.aggregate(avs=Avg('sal')))
    avgsal=Emp.objects.aggregate(avs=Avg('sal'))['avs']
    QSLEDO=Emp.objects.select_related('deptno').filter(sal__gt=avgsal)
    data=Dept.objects.values('deptno').filter(dname='RESEARCH')
    print(data)
    print(data[0])
    print(data[0]['deptno'])
    print(Emp.objects.filter(deptno=data[0]['deptno']))
    d={'QSLEDO':QSLEDO}
    return render(request,'aggregate.html',d)

def annotate(request):
    QSLEDO=Emp.objects.select_related('deptno').annotate(loen=Length('empname')).filter(loen__gt=5)
    print(Emp.objects.values('deptno').annotate(Avg('sal')))
    QSLEDO=Emp.objects.values('deptno').annotate(Avg('sal')).filter(deptno=10)
    
    d={'QSLEDO':QSLEDO}
    return render (request,'annotate.html',d)