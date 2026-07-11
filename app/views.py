from django.shortcuts import render
from .models import Student

# Create your views here.
def home(request):
    students = Student.objects.all()#query set of all students
    # students= Student.objects.filter(address='ktm',name='ujjwal')
    # students= Student.objects.exclude(name='ujjwal')
    # students= Student.objects.order_by('?')#order by age
    # students= Student.objects.values('name', 'age')[:2]

    # students= Student.objects.get(id=1)
    # students= Student.objects.first()
    # students= Student.objects.last()
    # students= Student.objects.count()
    # students= Student.objects.exists()
    # students= Student.objects.filter(age__gt=20)
    # students= Student.objects.latest('name')
    # students= Student.objects.earliest('name')
    # students= Student.objects.create(name='ujjwal', age=20, address='ktm')

    # students= students.filter(name='ujjwal').update(age=21)
    # students= students.filter(name__endswith='wal').delete()
    # students= students.filter(name__startswith='ujjwal').update(age=22)
    # students= students.filter(name__icontains='ujjwal').update(age=23)
    # students= students.filter(name__in=['ujjwal', 'ram']).update(age=24)



    

    return render(request, 'home.html', {'students': students})