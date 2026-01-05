from django.shortcuts import render
from myApp.models import *

def studentMarkPage(request):

    student=StudentModel.objects.all()
    if request.method == 'POST':
        name=request.POST.get('name')
        roll=request.POST.get('roll')
        english=request.POST.get('english')
        bangla=request.POST.get('bangla')
        computer=request.POST.get('computer')
        python=request.POST.get('python')

        student=StudentModel(
            name=name,
            roll=roll,
            english=english,
            bangla=bangla,
            computer=computer,
            python=python
        )
        student.save()
    context={
        'students':student
    }
    return render(request, 'student-marks.html', context)



def studentGpa(request):

    student_gpa=StudentModel.objects.all()
    context={
        'students_gpa':student_gpa
    }
    return render(request, 'student-gpa.html', context)