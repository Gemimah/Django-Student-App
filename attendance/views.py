from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.utils import timezone
from django.contrib import messages

from attendance.forms import AttendanceForm
from .models import Student, Attendance


def add_student(request):
    if request.method == 'POST':
        form = AttendanceForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Student added successfully!')
        
            form = AttendanceForm()  
    else:
        form = AttendanceForm()

    return render(request, 'attendance/add_student.html', {'form': form})


def mark_attendance(request):
    students = Student.objects.all()
    if request.method == 'POST':
        date = timezone.now().date()
        
        
        for student in students:
            present_key = f'present_{student.id}'
            is_present = present_key in request.POST
            
        
            attendance, created = Attendance.objects.get_or_create(
                student=student,
                date=date,
                defaults={'present': is_present}
            )
            if not created:
                attendance.present = is_present
                attendance.save()
        
        messages.success(request, 'Attendance marked successfully!')
        return redirect('attendance_list')
    
    return render(request, 'attendance/mark_attendance.html', {'students': students})


def attendance_list(request):
    attendance_records = Attendance.objects.select_related('student').all()
    return render(request, 'attendance/attendance_list.html', {'attendance_records': attendance_records})


def students_list(request):
    students = Student.objects.all()

    return render(request, 'attendance/students_list.html', {'students': students})

def student_list_json(request):
    students = Student.objects.all().values('id', 'name', 'email')
    return JsonResponse(list(students), safe=False)
