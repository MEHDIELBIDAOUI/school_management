from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.db.models import Avg, Count, Q
from django.http import JsonResponse, HttpResponse
from django.template.loader import get_template
from datetime import datetime, date
from .models import (
    User, Classe, Subject, Student, Teacher, 
    Grade, Absence, Schedule
)
from .forms import (
    UserRegistrationForm, StudentForm, TeacherForm, 
    ClasseForm, SubjectForm, GradeForm, AbsenceForm, ScheduleForm
)

def home(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')
    return render(request, 'core/home.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('core:dashboard')
        else:
            messages.error(request, 'Identifiants invalides')
    return render(request, 'core/login.html')

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('core:dashboard')
        
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            
            # Create associated profile based on user_type
            import uuid
            if user.user_type == 'student':
                # Generate a unique student number
                student_number = f"STU{uuid.uuid4().hex[:8].upper()}"
                Student.objects.create(user=user, student_number=student_number)
            elif user.user_type == 'teacher':
                # Generate a unique employee number
                employee_number = f"TCH{uuid.uuid4().hex[:8].upper()}"
                Teacher.objects.create(user=user, employee_number=employee_number)
                
            login(request, user)
            messages.success(request, 'Compte ou créer avec succès !')
            return redirect('core:dashboard')
    else:
        form = UserRegistrationForm()
    
    return render(request, 'core/signup.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('core:login')

@login_required
def dashboard(request):
    user = request.user
    
    if user.user_type == 'admin':
        # Admin dashboard
        stats = {
            'total_students': Student.objects.count(),
            'total_teachers': Teacher.objects.count(),
            'total_classes': Classe.objects.count(),
            'total_subjects': Subject.objects.count(),
            'recent_grades': Grade.objects.all()[:10],
            'recent_absences': Absence.objects.all()[:10],
        }
        return render(request, 'core/dashboard_admin.html', stats)
    
    elif user.user_type == 'teacher':
        try:
            teacher = Teacher.objects.get(user=user)
            stats = {
                'teacher': teacher,
                'classes': teacher.classes.all(),
                'subjects': teacher.subjects.all(),
                'recent_grades': Grade.objects.filter(teacher=teacher)[:10],
                'recent_absences': Absence.objects.filter(teacher=teacher)[:10],
            }
            return render(request, 'core/dashboard_teacher.html', stats)
        except Teacher.DoesNotExist:
            messages.error(request, 'Profil professeur non trouvé')
            return redirect('core:login')
    
    elif user.user_type == 'student':
        try:
            student = Student.objects.get(user=user)
            stats = {
                'student': student,
                'grades': Grade.objects.filter(student=student).order_by('-date')[:10],
                'absences': Absence.objects.filter(student=student).order_by('-date')[:10],
                'average': student.get_average(),
            }
            return render(request, 'core/dashboard_student_v2.html', stats)
        except Student.DoesNotExist:
            messages.error(request, 'Profil étudiant non trouvé')
            return redirect('core:login')
    
    return redirect('core:login')

# Student Views
@login_required
def student_list(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    students = Student.objects.all()
    classes = Classe.objects.all()
    return render(request, 'core/student_list.html', {'students': students, 'classes': classes})

@login_required
def student_add(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Étudiant ajouté avec succès')
            return redirect('core:student_list')
    else:
        form = StudentForm()
    return render(request, 'core/student_form.html', {'form': form, 'title': 'Ajouter un étudiant'})

@login_required
def student_detail(request, pk):
    student = get_object_or_404(Student, pk=pk)
    
    # Check permissions
    if request.user.user_type == 'student' and student.user != request.user:
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    grades = Grade.objects.filter(student=student).order_by('-date')
    absences = Absence.objects.filter(student=student).order_by('-date')
    
    return render(request, 'core/student_detail.html', {
        'student': student,
        'grades': grades,
        'absences': absences,
    })

@login_required
def student_edit(request, pk):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, 'Étudiant modifié avec succès')
            return redirect('core:student_detail', pk=student.pk)
    else:
        form = StudentForm(instance=student)
    return render(request, 'core/student_form.html', {'form': form, 'title': 'Modifier un étudiant'})

@login_required
def student_delete(request, pk):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.delete()
        messages.success(request, 'Étudiant supprimé avec succès')
        return redirect('student_list')
    return render(request, 'core/student_confirm_delete.html', {'student': student})

# Teacher Views
@login_required
def teacher_list(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    teachers = Teacher.objects.all()
    subjects = Subject.objects.all()
    return render(request, 'core/teacher_list.html', {'teachers': teachers, 'subjects': subjects})

@login_required
def teacher_add(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        form = TeacherForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Professeur ajouté avec succès')
            return redirect('core:teacher_list')
    else:
        form = TeacherForm()
    return render(request, 'core/teacher_form.html', {'form': form, 'title': 'Ajouter un professeur'})

@login_required
def teacher_detail(request, pk):
    teacher = get_object_or_404(Teacher, pk=pk)
    return render(request, 'core/teacher_detail.html', {'teacher': teacher})

@login_required
def teacher_edit(request, pk):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        form = TeacherForm(request.POST, instance=teacher)
        if form.is_valid():
            form.save()
            messages.success(request, 'Professeur modifié avec succès')
            return redirect('core:teacher_detail', pk=teacher.pk)
    else:
        form = TeacherForm(instance=teacher)
    return render(request, 'core/teacher_form.html', {'form': form, 'title': 'Modifier un professeur'})

@login_required
def teacher_delete(request, pk):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    teacher = get_object_or_404(Teacher, pk=pk)
    if request.method == 'POST':
        teacher.delete()
        messages.success(request, 'Professeur supprimé avec succès')
        return redirect('teacher_list')
    return render(request, 'core/teacher_confirm_delete.html', {'teacher': teacher})

# Class Views
@login_required
def classe_list(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    classes = Classe.objects.all()
    total_students = Student.objects.count()
    return render(request, 'core/classe_list.html', {'classes': classes, 'total_students': total_students})

@login_required
def classe_add(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        form = ClasseForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Classe ajoutée avec succès')
            return redirect('core:classe_list')
    else:
        form = ClasseForm()
    return render(request, 'core/classe_form.html', {'form': form, 'title': 'Ajouter une classe'})

@login_required
def classe_detail(request, pk):
    classe = get_object_or_404(Classe, pk=pk)
    students = Student.objects.filter(classe=classe)
    return render(request, 'core/classe_detail.html', {'classe': classe, 'students': students})

@login_required
def classe_edit(request, pk):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    classe = get_object_or_404(Classe, pk=pk)
    if request.method == 'POST':
        form = ClasseForm(request.POST, instance=classe)
        if form.is_valid():
            form.save()
            messages.success(request, 'Classe modifiée avec succès')
            return redirect('core:classe_detail', pk=classe.pk)
    else:
        form = ClasseForm(instance=classe)
    return render(request, 'core/classe_form.html', {'form': form, 'title': 'Modifier une classe'})

@login_required
def classe_delete(request, pk):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    classe = get_object_or_404(Classe, pk=pk)
    if request.method == 'POST':
        classe.delete()
        messages.success(request, 'Classe supprimée avec succès')
        return redirect('classe_list')
    return render(request, 'core/classe_confirm_delete.html', {'classe': classe})

# Subject Views
@login_required
def subject_list(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    subjects = Subject.objects.all()
    average_coefficient = subjects.aggregate(Avg('coefficient'))['coefficient__avg'] or 0
    return render(request, 'core/subject_list.html', {'subjects': subjects, 'average_coefficient': average_coefficient})

@login_required
def subject_add(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        form = SubjectForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Matière ajoutée avec succès')
            return redirect('core:subject_list')
    else:
        form = SubjectForm()
    return render(request, 'core/subject_form.html', {'form': form, 'title': 'Ajouter une matière'})

@login_required
def subject_edit(request, pk):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        form = SubjectForm(request.POST, instance=subject)
        if form.is_valid():
            form.save()
            messages.success(request, 'Matière modifiée avec succès')
            return redirect('core:subject_list')
    else:
        form = SubjectForm(instance=subject)
    return render(request, 'core/subject_form.html', {'form': form, 'title': 'Modifier une matière'})

@login_required
def subject_delete(request, pk):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    subject = get_object_or_404(Subject, pk=pk)
    if request.method == 'POST':
        subject.delete()
        messages.success(request, 'Matière supprimée avec succès')
        return redirect('subject_list')
    return render(request, 'core/subject_confirm_delete.html', {'subject': subject})

# Grade Views
@login_required
def grade_list(request):
    if request.user.user_type == 'student':
        student = Student.objects.get(user=request.user)
        grades = Grade.objects.filter(student=student).order_by('-date')
    elif request.user.user_type == 'teacher':
        teacher = Teacher.objects.get(user=request.user)
        grades = Grade.objects.filter(teacher=teacher).order_by('-date')
    else:  # admin
        grades = Grade.objects.all().order_by('-date')
    
    return render(request, 'core/grade_list.html', {'grades': grades})

@login_required
def grade_add(request):
    if request.user.user_type != 'teacher':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    teacher = Teacher.objects.get(user=request.user)
    
    if request.method == 'POST':
        form = GradeForm(request.POST, teacher=teacher)
        if form.is_valid():
            grade = form.save(commit=False)
            grade.teacher = teacher
            grade.save()
            messages.success(request, 'Note ajoutée avec succès')
            return redirect('core:grade_list')
    else:
        form = GradeForm(teacher=teacher)
    return render(request, 'core/grade_form.html', {'form': form, 'title': 'Ajouter une note'})

@login_required
def grade_edit(request, pk):
    grade = get_object_or_404(Grade, pk=pk)
    
    # Check permissions
    if request.user.user_type == 'teacher' and grade.teacher.user != request.user:
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    elif request.user.user_type == 'student' and grade.student.user != request.user:
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        form = GradeForm(request.POST, instance=grade)
        if form.is_valid():
            form.save()
            messages.success(request, 'Note modifiée avec succès')
            return redirect('core:grade_list')
    else:
        form = GradeForm(instance=grade)
    return render(request, 'core/grade_form.html', {'form': form, 'title': 'Modifier une note'})

@login_required
def grade_delete(request, pk):
    grade = get_object_or_404(Grade, pk=pk)
    
    # Check permissions
    if request.user.user_type == 'teacher' and grade.teacher.user != request.user:
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    elif request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        grade.delete()
        messages.success(request, 'Note supprimée avec succès')
        return redirect('grade_list')
    return render(request, 'core/grade_confirm_delete.html', {'grade': grade})

# Absence Views
@login_required
def absence_list(request):
    if request.user.user_type == 'student':
        student = Student.objects.get(user=request.user)
        absences = Absence.objects.filter(student=student).order_by('-date')
    elif request.user.user_type == 'teacher':
        teacher = Teacher.objects.get(user=request.user)
        absences = Absence.objects.filter(teacher=teacher).order_by('-date')
    else:  # admin
        absences = Absence.objects.all().order_by('-date')
    
    return render(request, 'core/absence_list.html', {'absences': absences})

@login_required
def absence_add(request):
    if request.user.user_type != 'teacher':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    teacher = Teacher.objects.get(user=request.user)
    
    if request.method == 'POST':
        form = AbsenceForm(request.POST, teacher=teacher)
        if form.is_valid():
            absence = form.save(commit=False)
            absence.teacher = teacher
            absence.save()
            messages.success(request, 'Absence enregistrée avec succès')
            return redirect('core:absence_list')
    else:
        form = AbsenceForm(teacher=teacher)
    return render(request, 'core/absence_form.html', {'form': form, 'title': 'Enregistrer une absence'})

@login_required
def absence_edit(request, pk):
    absence = get_object_or_404(Absence, pk=pk)
    
    # Check permissions
    if request.user.user_type == 'teacher' and absence.teacher.user != request.user:
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    elif request.user.user_type == 'student' and absence.student.user != request.user:
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        form = AbsenceForm(request.POST, instance=absence)
        if form.is_valid():
            form.save()
            messages.success(request, 'Absence modifiée avec succès')
            return redirect('core:absence_list')
    else:
        form = AbsenceForm(instance=absence)
    return render(request, 'core/absence_form.html', {'form': form, 'title': 'Modifier une absence'})

@login_required
def absence_delete(request, pk):
    absence = get_object_or_404(Absence, pk=pk)
    
    # Check permissions
    if request.user.user_type == 'teacher' and absence.teacher.user != request.user:
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    elif request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        absence.delete()
        messages.success(request, 'Absence supprimée avec succès')
        return redirect('absence_list')
    return render(request, 'core/absence_confirm_delete.html', {'absence': absence})

# Schedule Views
@login_required
def schedule_list(request):
    if request.user.user_type == 'student':
        student = Student.objects.get(user=request.user)
        if student.classe:
            schedules = Schedule.objects.filter(classe=student.classe).order_by('day', 'start_time')
        else:
            schedules = Schedule.objects.none()
    elif request.user.user_type == 'teacher':
        teacher = Teacher.objects.get(user=request.user)
        schedules = Schedule.objects.filter(teacher=teacher).order_by('day', 'start_time')
    else:  # admin
        schedules = Schedule.objects.all().order_by('day', 'start_time')
    
    return render(request, 'core/schedule_list.html', {'schedules': schedules})

@login_required
def schedule_add(request):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        form = ScheduleForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Séance ajoutée avec succès')
            return redirect('core:schedule_list')
    else:
        form = ScheduleForm()
    return render(request, 'core/schedule_form.html', {'form': form, 'title': 'Ajouter une séance'})

@login_required
def schedule_edit(request, pk):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    schedule = get_object_or_404(Schedule, pk=pk)
    if request.method == 'POST':
        form = ScheduleForm(request.POST, instance=schedule)
        if form.is_valid():
            form.save()
            messages.success(request, 'Séance modifiée avec succès')
            return redirect('core:schedule_list')
    else:
        form = ScheduleForm(instance=schedule)
    return render(request, 'core/schedule_form.html', {'form': form, 'title': 'Modifier une séance'})

@login_required
def schedule_delete(request, pk):
    if request.user.user_type != 'admin':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    schedule = get_object_or_404(Schedule, pk=pk)
    if request.method == 'POST':
        schedule.delete()
        messages.success(request, 'Séance supprimée avec succès')
        return redirect('schedule_list')
    return render(request, 'core/schedule_confirm_delete.html', {'schedule': schedule})

# Student Specific Views
@login_required
def my_grades(request):
    if request.user.user_type != 'student':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    student = Student.objects.get(user=request.user)
    grades = Grade.objects.filter(student=student).order_by('-date')
    return render(request, 'core/my_grades.html', {'student': student, 'grades': grades})

@login_required
def my_absences(request):
    if request.user.user_type != 'student':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    student = Student.objects.get(user=request.user)
    absences = Absence.objects.filter(student=student).order_by('-date')
    return render(request, 'core/my_absences.html', {'student': student, 'absences': absences})

@login_required
def my_schedule(request):
    if request.user.user_type != 'student':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    student = Student.objects.get(user=request.user)
    if student.classe:
        schedules = Schedule.objects.filter(classe=student.classe).order_by('day', 'start_time')
    else:
        schedules = Schedule.objects.none()
    return render(request, 'core/my_schedule.html', {'student': student, 'schedules': schedules})

# Teacher Specific Views
@login_required
def my_classes(request):
    if request.user.user_type != 'teacher':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    teacher = Teacher.objects.get(user=request.user)
    return render(request, 'core/my_classes.html', {'teacher': teacher})

@login_required
def add_grade(request):
    if request.user.user_type != 'teacher':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    return grade_add(request)

@login_required
def mark_absence(request):
    if request.user.user_type != 'teacher':
        messages.error(request, 'Accès non autorisé')
        return redirect('core:dashboard')
    
    return absence_add(request)
