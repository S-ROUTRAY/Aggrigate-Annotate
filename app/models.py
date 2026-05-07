from django.db import models

# Create your models here.
class Dept(models.Model):
    deptno=models.IntegerField(primary_key=True)
    dname=models.CharField(max_length=100, unique=True)
    loc=models.CharField(max_length=100)
    
    def __str__(self):
        return str(self.deptno)
    
class Emp(models.Model):
    empno=models.IntegerField(primary_key=True)
    empname=models.CharField(max_length=100)
    job=models.CharField(max_length=100)
    mgr=models.ForeignKey('self', on_delete=models.SET_NULL,null=True,blank=True)
    hiredate=models.DateField()
    sal=models.DecimalField(max_digits=10,decimal_places=2)
    comm=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    deptno=models.ForeignKey(Dept,on_delete=models.CASCADE)
    
    def __str__(self):
        return str(self.empno) + self.empname
    
class Salgrade(models.Model):
    grade=models.CharField(max_length=4,primary_key=True)
    low_sal=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)
    high_sal=models.DecimalField(max_digits=10,decimal_places=2,null=True,blank=True)