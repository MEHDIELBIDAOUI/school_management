from django.urls import path
from . import views

app_name = 'core'

urlpatterns = [
    # Auth views
    path('', views.home, name='home'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    
    # Student URLs
    path('students/', views.student_list, name='student_list'),
    path('students/add/', views.student_add, name='student_add'),
    path('students/<int:pk>/', views.student_detail, name='student_detail'),
    path('students/<int:pk>/edit/', views.student_edit, name='student_edit'),
    path('students/<int:pk>/delete/', views.student_delete, name='student_delete'),
    
    # Teacher URLs
    path('teachers/', views.teacher_list, name='teacher_list'),
    path('teachers/add/', views.teacher_add, name='teacher_add'),
    path('teachers/<int:pk>/', views.teacher_detail, name='teacher_detail'),
    path('teachers/<int:pk>/edit/', views.teacher_edit, name='teacher_edit'),
    path('teachers/<int:pk>/delete/', views.teacher_delete, name='teacher_delete'),
    
    # Class URLs
    path('classes/', views.classe_list, name='classe_list'),
    path('classes/add/', views.classe_add, name='classe_add'),
    path('classes/<int:pk>/', views.classe_detail, name='classe_detail'),
    path('classes/<int:pk>/edit/', views.classe_edit, name='classe_edit'),
    path('classes/<int:pk>/delete/', views.classe_delete, name='classe_delete'),
    
    # Subject URLs
    path('subjects/', views.subject_list, name='subject_list'),
    path('subjects/add/', views.subject_add, name='subject_add'),
    path('subjects/<int:pk>/edit/', views.subject_edit, name='subject_edit'),
    path('subjects/<int:pk>/delete/', views.subject_delete, name='subject_delete'),
    
    # Grade URLs
    path('grades/', views.grade_list, name='grade_list'),
    path('grades/add/', views.grade_add, name='grade_add'),
    path('grades/<int:pk>/edit/', views.grade_edit, name='grade_edit'),
    path('grades/<int:pk>/delete/', views.grade_delete, name='grade_delete'),
    
    # Absence URLs
    path('absences/', views.absence_list, name='absence_list'),
    path('absences/add/', views.absence_add, name='absence_add'),
    path('absences/<int:pk>/edit/', views.absence_edit, name='absence_edit'),
    path('absences/<int:pk>/delete/', views.absence_delete, name='absence_delete'),
    
    # Schedule URLs
    path('schedule/', views.schedule_list, name='schedule_list'),
    path('schedule/add/', views.schedule_add, name='schedule_add'),
    path('schedule/<int:pk>/edit/', views.schedule_edit, name='schedule_edit'),
    path('schedule/<int:pk>/delete/', views.schedule_delete, name='schedule_delete'),
    
    # Student specific views
    path('my-grades/', views.my_grades, name='my_grades'),
    path('my-absences/', views.my_absences, name='my_absences'),
    path('my-schedule/', views.my_schedule, name='my_schedule'),
    
    # Teacher specific views
    path('my-classes/', views.my_classes, name='my_classes'),
    path('add-grade/', views.add_grade, name='add_grade'),
    path('mark-absence/', views.mark_absence, name='mark_absence'),
]
