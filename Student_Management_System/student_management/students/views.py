from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from django.contrib import messages

def home(request):
    students = Student.objects.all()
    return render(request, 'students/home.html', {'students': students})

def add_student(request):
    if request.method == 'POST':
        name = request.POST['name']
        email = request.POST['email']
        age = request.POST['age']
        gender = request.POST['gender']
        course = request.POST['course']
        Student.objects.create(name=name, email=email, age=age, gender=gender, course=course)
        messages.success(request, 'Student added successfully!')
        return redirect('home')
    return render(request, 'students/add_student.html')

def edit_student(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.age = request.POST['age']
        student.gender = request.POST['gender']
        student.course = request.POST['course']
        student.save()
        messages.success(request, 'Student updated successfully!')
        return redirect('home')
    return render(request, 'students/edit_student.html', {'student': student})

def delete_student(request, id):
    student = get_object_or_404(Student, id=id)
    student.delete()
    messages.warning(request, 'Student deleted successfully!')
    return redirect('home')
