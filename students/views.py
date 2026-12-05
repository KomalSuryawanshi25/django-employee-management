from django.shortcuts import render , redirect

# Create your views here.

from .models import Student


def student_list(request):
    query = request.GET.get("q")

    if query:
        students = Student.objects.filter(
            name__icontains=query
        ) | Student.objects.filter(
            email__icontains=query
        ) | Student.objects.filter(
            course__icontains=query
        )
    else:
        students = Student.objects.all()

    total_students = Student.objects.count()
    active_students = Student.objects.filter(status="Active").count()
    inactive_students = Student.objects.filter(status="Inactive").count()
    total_courses = Student.objects.values("course").distinct().count()

    return render(request, "students/student_list.html", {
        "students": students,
        "query": query,
        "total_students": total_students,
        "active_students": active_students,
        "inactive_students": inactive_students,
        "total_courses": total_courses
    })

def add_student(request):
    if request.method == "POST":
        name = request.POST["name"]
        email = request.POST["email"]
        phone = request.POST["phone"]
        age = request.POST["age"]
        course = request.POST["course"]
        joining_date = request.POST["joining_date"]
        status = request.POST["status"]

        Student.objects.create(
            name=name,
            email=email,
            phone=phone,
            age=age,
            course=course,
            joining_date=joining_date,
            status=status
        )

        return redirect("/")

    return render(request, "students/student_form.html")

def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST["name"]
        student.email = request.POST["email"]
        student.phone = request.POST["phone"]
        student.age = request.POST["age"]
        student.course = request.POST["course"]
        student.joining_date = request.POST["joining_date"]
        student.status = request.POST["status"]

        student.save()

        return redirect("/")

    return render(request, "students/student_form.html", {
        "student": student
    })

def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()

    return redirect("/")