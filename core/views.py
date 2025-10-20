from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import LoginForm
from .models import Course, StudentCourseRegistration


# ---------------------------
# ✅ HOME
# ---------------------------
def home(request):
    return render(request, 'core/home.html')


# ---------------------------
# ✅ LOGIN VIEWS
# ---------------------------
def student_login(request):
    return login_view(request, role='student')


def teacher_login(request):
    return login_view(request, role='teacher')


def staff_login(request):
    return login_view(request, role='staff')


def login_view(request, role):
    form = LoginForm(request, data=request.POST or None)
    error = None

    if request.method == 'POST':
        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data.get('username'),
                password=form.cleaned_data.get('password')
            )
            if user is not None and user.role == role:
                login(request, user)
                return redirect(f'{role}_dashboard')
            else:
                error = "Invalid credentials or incorrect role."

    return render(request, 'core/login.html', {
        'form': form,
        'role': role,
        'error': error
    })


# ---------------------------
# ✅ DASHBOARDS
# ---------------------------
@login_required
def student_dashboard(request):
    return render(request, 'dashboards/student_dashboard.html')


@login_required
def teacher_dashboard(request):
    return render(request, 'dashboards/teacher_dashboard.html')


@login_required
def staff_dashboard(request):
    """Staff dashboard showing pending and approved course registrations."""
    if request.user.role != 'staff':
        return redirect('home')

    pending_registrations = StudentCourseRegistration.objects.filter(approved=False)
    approved_registrations = StudentCourseRegistration.objects.filter(approved=True)

    context = {
        'pending_registrations': pending_registrations,
        'approved_registrations': approved_registrations,
    }
    return render(request, 'dashboards/staff_dashboard.html', context)


# ======================================================
# ✅ STUDENT COURSE MANAGEMENT
# ======================================================
@login_required
def student_courses(request):
    """Show all courses and allow the logged-in student to view and add theirs."""
    if request.user.role != 'student':
        return redirect('home')

    student = request.user

    # Fetch all available courses
    all_courses = Course.objects.all()

    # Fetch courses the student is already registered for
    registered_courses = StudentCourseRegistration.objects.filter(student=student).select_related('course')

    # Extract Course objects for convenience
    registered_course_list = [r.course for r in registered_courses]

    # Available courses (not registered)
    available_courses = all_courses.exclude(id__in=[c.id for c in registered_course_list])

    context = {
        'registered_courses': registered_course_list,
        'available_courses': available_courses,
    }
    return render(request, 'courses/student_courses.html', context)


@login_required
def register_course(request, course_id):
    """Allow student to register/enroll for a course."""
    if request.user.role != 'student':
        return redirect('home')

    course = get_object_or_404(Course, id=course_id)
    registration, created = StudentCourseRegistration.objects.get_or_create(
        student=request.user,
        course=course
    )

    if created:
        messages.success(request, f"You have successfully registered for {course.name}. Awaiting staff approval.")
    else:
        messages.info(request, f"You are already registered for {course.name}.")

    return redirect('student_courses')


@login_required
def remove_student_course(request, registration_id):
    """Allow a student to remove/unregister from a course."""
    if request.user.role != 'student':
        return redirect('home')

    registration = get_object_or_404(StudentCourseRegistration, id=registration_id, student=request.user)
    course_name = registration.course.name
    registration.delete()
    messages.info(request, f"You have successfully unregistered from {course_name}.")
    return redirect('student_courses')


# ======================================================
# ✅ STAFF COURSE APPROVAL
# ======================================================
@login_required
def approve_course(request, registration_id):
    """Staff approves a student’s course registration."""
    if request.user.role != 'staff':
        return redirect('home')

    registration = get_object_or_404(StudentCourseRegistration, id=registration_id)
    registration.approved = True
    registration.save()
    messages.success(request, f"Approved {registration.student.username} for {registration.course.name}.")
    return redirect('staff_dashboard')


@login_required
def reject_course(request, registration_id):
    """Staff rejects (deletes) a student’s course registration."""
    if request.user.role != 'staff':
        return redirect('home')

    registration = get_object_or_404(StudentCourseRegistration, id=registration_id)
    registration.delete()
    messages.error(request, f"Rejected registration for {registration.student.username}.")
    return redirect('staff_dashboard')

@login_required
def staff_courses(request):
    return render(request, 'dashboards/staff_courses.html')
