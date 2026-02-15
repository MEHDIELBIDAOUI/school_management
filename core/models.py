from django.db import models
from django.contrib.auth.models import AbstractUser
from django.core.validators import RegexValidator
from datetime import date

class User(AbstractUser):
    USER_TYPE_CHOICES = (
        ('admin', 'Administrateur'),
        ('teacher', 'Professeur'),
        ('student', 'Étudiant'),
    )
    user_type = models.CharField(max_length=10, choices=USER_TYPE_CHOICES, default='student')
    phone = models.CharField(max_length=15, blank=True, null=True)
    address = models.TextField(blank=True, null=True)
    birth_date = models.DateField(null=True, blank=True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.get_user_type_display()})"

class Classe(models.Model):
    name = models.CharField(max_length=100, unique=True)
    level = models.CharField(max_length=50)
    description = models.TextField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Classe"
        verbose_name_plural = "Classes"

class Subject(models.Model):
    name = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    description = models.TextField(blank=True, null=True)
    coefficient = models.DecimalField(max_digits=3, decimal_places=1, default=1.0)
    
    def __str__(self):
        return f"{self.name} ({self.code})"
    
    class Meta:
        verbose_name = "Matière"
        verbose_name_plural = "Matières"

class Student(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='student_profile')
    student_number = models.CharField(max_length=20, unique=True)
    classe = models.ForeignKey(Classe, on_delete=models.SET_NULL, null=True, blank=True)
    enrollment_date = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.user.first_name} {self.user.last_name} - {self.student_number}"
    
    def get_average(self):
        grades = Grade.objects.filter(student=self)
        if grades.exists():
            total = sum(grade.value * grade.subject.coefficient for grade in grades)
            total_coeff = sum(grade.subject.coefficient for grade in grades)
            return round(total / total_coeff, 2) if total_coeff > 0 else 0
        return 0
    
    class Meta:
        verbose_name = "Étudiant"
        verbose_name_plural = "Étudiants"

class Teacher(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='teacher_profile')
    employee_number = models.CharField(max_length=20, unique=True)
    subjects = models.ManyToManyField(Subject, related_name='teachers')
    classes = models.ManyToManyField(Classe, related_name='teachers')
    hire_date = models.DateField(auto_now_add=True)
    
    def __str__(self):
        return f"Prof. {self.user.first_name} {self.user.last_name}"
    
    class Meta:
        verbose_name = "Professeur"
        verbose_name_plural = "Professeurs"

class Grade(models.Model):
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='grades')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='grades')
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='grades_given')
    value = models.DecimalField(max_digits=5, decimal_places=2)
    max_value = models.DecimalField(max_digits=5, decimal_places=2, default=20)
    evaluation_type = models.CharField(max_length=50, choices=[
        ('exam', 'Examen'),
        ('quiz', 'Interrogation'),
        ('homework', 'Devoir'),
        ('project', 'Projet'),
    ], default='exam')
    date = models.DateField(auto_now_add=True)
    comments = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.student} - {self.subject}: {self.value}/{self.max_value}"
    
    class Meta:
        verbose_name = "Note"
        verbose_name_plural = "Notes"
        ordering = ['-date']

class Absence(models.Model):
    STATUS_CHOICES = (
        ('present', 'Présent'),
        ('absent', 'Absent'),
        ('late', 'En retard'),
        ('justified', 'Justifié'),
    )
    
    student = models.ForeignKey(Student, on_delete=models.CASCADE, related_name='absences')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='absences')
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='absences_recorded')
    date = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='present')
    justification = models.TextField(blank=True, null=True)
    recorded_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.student} - {self.subject} ({self.get_status_display()}) - {self.date}"
    
    class Meta:
        verbose_name = "Absence"
        verbose_name_plural = "Absences"
        ordering = ['-date']

class Schedule(models.Model):
    DAY_CHOICES = (
        ('monday', 'Lundi'),
        ('tuesday', 'Mardi'),
        ('wednesday', 'Mercredi'),
        ('thursday', 'Jeudi'),
        ('friday', 'Vendredi'),
        ('saturday', 'Samedi'),
    )
    
    classe = models.ForeignKey(Classe, on_delete=models.CASCADE, related_name='schedules')
    subject = models.ForeignKey(Subject, on_delete=models.CASCADE, related_name='schedules')
    teacher = models.ForeignKey(Teacher, on_delete=models.CASCADE, related_name='schedules')
    day = models.CharField(max_length=10, choices=DAY_CHOICES)
    start_time = models.TimeField()
    end_time = models.TimeField()
    room = models.CharField(max_length=50)
    semester = models.CharField(max_length=20, default='Semestre 1')
    
    def __str__(self):
        return f"{self.classe} - {self.subject} - {self.get_day_display()} {self.start_time}-{self.end_time}"
    
    class Meta:
        verbose_name = "Emploi du temps"
        verbose_name_plural = "Emplois du temps"
        ordering = ['day', 'start_time']
