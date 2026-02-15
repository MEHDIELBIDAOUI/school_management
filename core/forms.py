from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import (
    User, Classe, Subject, Student, Teacher, 
    Grade, Absence, Schedule
)

class UserRegistrationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=30, required=True)
    last_name = forms.CharField(max_length=30, required=True)
    user_type = forms.ChoiceField(choices=User.USER_TYPE_CHOICES, required=True)
    phone = forms.CharField(max_length=15, required=False)
    address = forms.CharField(widget=forms.Textarea, required=False)
    birth_date = forms.DateField(required=False, widget=forms.DateInput(attrs={'type': 'date'}))
    
    class Meta:
        model = User
        fields = ('username', 'email', 'first_name', 'last_name', 'user_type', 
                 'phone', 'address', 'birth_date', 'password1', 'password2')

class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ('student_number', 'classe')
        widgets = {
            'student_number': forms.TextInput(attrs={'class': 'form-control'}),
            'classe': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['classe'].queryset = Classe.objects.all()
        self.fields['classe'].empty_label = "Sélectionner une classe"

class TeacherForm(forms.ModelForm):
    class Meta:
        model = Teacher
        fields = ('employee_number', 'subjects', 'classes')
        widgets = {
            'employee_number': forms.TextInput(attrs={'class': 'form-control'}),
            'subjects': forms.CheckboxSelectMultiple(),
            'classes': forms.CheckboxSelectMultiple(),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['subjects'].queryset = Subject.objects.all()
        self.fields['classes'].queryset = Classe.objects.all()

class ClasseForm(forms.ModelForm):
    class Meta:
        model = Classe
        fields = ('name', 'level', 'description')
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),
            'level': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

class SubjectForm(forms.ModelForm):
    class Meta:
        model = Subject
        fields = ('name', 'code', 'description', 'coefficient')
        widgets = {
            'name': forms.TextInput(attrs={'class': 'w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-warning-500 focus:border-warning-500'}),
            'code': forms.TextInput(attrs={'class': 'w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-warning-500 focus:border-warning-500'}),
            'description': forms.Textarea(attrs={'class': 'w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-warning-500 focus:border-warning-500', 'rows': 3}),
            'coefficient': forms.NumberInput(attrs={'class': 'w-full px-3 py-2 border border-gray-300 rounded-lg focus:ring-2 focus:ring-warning-500 focus:border-warning-500', 'step': '0.1', 'min': '0.1'}),
        }

class GradeForm(forms.ModelForm):
    class Meta:
        model = Grade
        fields = ('student', 'subject', 'value', 'max_value', 'evaluation_type', 'comments')
        widgets = {
            'student': forms.Select(attrs={'class': 'w-full pl-10 pr-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors'}),
            'subject': forms.Select(attrs={'class': 'w-full pl-10 pr-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors'}),
            'value': forms.NumberInput(attrs={'class': 'w-full pl-10 pr-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors', 'step': '0.01'}),
            'max_value': forms.NumberInput(attrs={'class': 'w-full pl-10 pr-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors', 'step': '0.01'}),
            'evaluation_type': forms.Select(attrs={'class': 'w-full pl-10 pr-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors'}),
            'comments': forms.Textarea(attrs={'class': 'w-full px-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors', 'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        teacher = kwargs.pop('teacher', None)
        super().__init__(*args, **kwargs)
        
        if teacher:
            # Filter students by teacher's classes
            students = Student.objects.filter(classe__in=teacher.classes.all())
            self.fields['student'].queryset = students
            
            # Filter subjects by teacher's subjects
            self.fields['subject'].queryset = teacher.subjects.all()
        
        self.fields['student'].empty_label = "Sélectionner un étudiant"
        self.fields['subject'].empty_label = "Sélectionner une matière"

class AbsenceForm(forms.ModelForm):
    class Meta:
        model = Absence
        fields = ('student', 'subject', 'date', 'status', 'justification')
        widgets = {
            'student': forms.Select(attrs={'class': 'w-full pl-10 pr-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors'}),
            'subject': forms.Select(attrs={'class': 'w-full pl-10 pr-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors'}),
            'date': forms.DateInput(attrs={'class': 'w-full pl-10 pr-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors', 'type': 'date'}),
            'status': forms.Select(attrs={'class': 'w-full pl-10 pr-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors'}),
            'justification': forms.Textarea(attrs={'class': 'w-full px-4 py-2.5 border border-gray-300 rounded-xl focus:ring-2 focus:ring-primary-500 focus:border-primary-500 transition-colors', 'rows': 3}),
        }

    def __init__(self, *args, **kwargs):
        teacher = kwargs.pop('teacher', None)
        super().__init__(*args, **kwargs)
        
        if teacher:
            # Filter students by teacher's classes
            students = Student.objects.filter(classe__in=teacher.classes.all())
            self.fields['student'].queryset = students
            
            # Filter subjects by teacher's subjects
            self.fields['subject'].queryset = teacher.subjects.all()
        
        self.fields['student'].empty_label = "Sélectionner un étudiant"
        self.fields['subject'].empty_label = "Sélectionner une matière"

class ScheduleForm(forms.ModelForm):
    class Meta:
        model = Schedule
        fields = ('classe', 'subject', 'teacher', 'day', 'start_time', 'end_time', 'room', 'semester')
        widgets = {
            'classe': forms.Select(attrs={'class': 'form-control'}),
            'subject': forms.Select(attrs={'class': 'form-control'}),
            'teacher': forms.Select(attrs={'class': 'form-control'}),
            'day': forms.Select(attrs={'class': 'form-control'}),
            'start_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'end_time': forms.TimeInput(attrs={'class': 'form-control', 'type': 'time'}),
            'room': forms.TextInput(attrs={'class': 'form-control'}),
            'semester': forms.TextInput(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['classe'].queryset = Classe.objects.all()
        self.fields['subject'].queryset = Subject.objects.all()
        self.fields['teacher'].queryset = Teacher.objects.all()
        
        self.fields['classe'].empty_label = "Sélectionner une classe"
        self.fields['subject'].empty_label = "Sélectionner une matière"
        self.fields['teacher'].empty_label = "Sélectionner un professeur"
