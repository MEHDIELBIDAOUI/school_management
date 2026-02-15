from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from .models import (
    User, Classe, Subject, Student, Teacher, 
    Grade, Absence, Schedule
)

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    list_display = ('username', 'email', 'first_name', 'last_name', 'user_type', 'is_staff')
    list_filter = ('user_type', 'is_staff', 'is_superuser', 'is_active')
    search_fields = ('username', 'first_name', 'last_name', 'email')
    
    fieldsets = BaseUserAdmin.fieldsets + (
        ('Informations supplémentaires', {
            'fields': ('user_type', 'phone', 'address', 'birth_date')
        }),
    )
    
    add_fieldsets = BaseUserAdmin.add_fieldsets + (
        ('Informations supplémentaires', {
            'fields': ('user_type', 'phone', 'address', 'birth_date')
        }),
    )

@admin.register(Classe)
class ClasseAdmin(admin.ModelAdmin):
    list_display = ('name', 'level', 'created_at')
    search_fields = ('name', 'level')
    list_filter = ('level',)

@admin.register(Subject)
class SubjectAdmin(admin.ModelAdmin):
    list_display = ('name', 'code', 'coefficient')
    search_fields = ('name', 'code')
    list_filter = ('coefficient',)

class StudentInline(admin.StackedInline):
    model = Student
    can_delete = False
    verbose_name_plural = 'Profil étudiant'

@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ('user', 'student_number', 'classe', 'enrollment_date')
    search_fields = ('user__first_name', 'user__last_name', 'student_number')
    list_filter = ('classe', 'enrollment_date')
    
    def get_average(self, obj):
        return obj.get_average()
    get_average.short_description = 'Moyenne'

class TeacherInline(admin.StackedInline):
    model = Teacher
    can_delete = False
    verbose_name_plural = 'Profil professeur'

@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ('user', 'employee_number', 'hire_date')
    search_fields = ('user__first_name', 'user__last_name', 'employee_number')
    filter_horizontal = ('subjects', 'classes')
    list_filter = ('hire_date',)

@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'teacher', 'value', 'max_value', 'evaluation_type', 'date')
    search_fields = ('student__user__first_name', 'student__user__last_name', 'subject__name')
    list_filter = ('subject', 'evaluation_type', 'date')
    date_hierarchy = 'date'

@admin.register(Absence)
class AbsenceAdmin(admin.ModelAdmin):
    list_display = ('student', 'subject', 'teacher', 'status', 'date', 'recorded_at')
    search_fields = ('student__user__first_name', 'student__user__last_name', 'subject__name')
    list_filter = ('status', 'subject', 'date')
    date_hierarchy = 'date'

@admin.register(Schedule)
class ScheduleAdmin(admin.ModelAdmin):
    list_display = ('classe', 'subject', 'teacher', 'day', 'start_time', 'end_time', 'room')
    search_fields = ('classe__name', 'subject__name', 'teacher__user__first_name', 'teacher__user__last_name')
    list_filter = ('day', 'semester', 'classe')
    ordering = ('day', 'start_time')
