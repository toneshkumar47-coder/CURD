from django.shortcuts import render, redirect
from .models import Student

def student_list(request):
    students = Student.objects.all()
    return render(request, 'students/student_list.html', {
        'students': students
    })


def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        roll_number = request.POST['roll_number']
        email = request.POST['email']
        department = request.POST['department']
        age = request.POST['age']

        Student.objects.create(
            name=name,
            roll_number=roll_number,
            email=email,
            department=department,
            age=age
        )

        return redirect('student_list')

    return render(request, 'students/add_student.html')