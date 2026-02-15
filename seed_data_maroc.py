#!/usr/bin/env python
"""
Seed data for School Management Platform (Morocco Context)
Run this script to populate the database with realistic Moroccan test data
"""

import os
import sys
import django
from datetime import date, timedelta
from decimal import Decimal

# Add the project directory to the Python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'school_management.settings')
django.setup()

from django.contrib.auth import get_user_model
from core.models import Classe, Subject, Student, Teacher, Grade, Absence, Schedule

User = get_user_model()

def clear_data():
    """Clear existing data"""
    print("🧹 Suppression des données existantes...")
    Grade.objects.all().delete()
    Absence.objects.all().delete()
    Schedule.objects.all().delete()
    Student.objects.all().delete()
    Teacher.objects.all().delete()
    Subject.objects.all().delete()
    Classe.objects.all().delete()
    User.objects.filter(user_type__in=['student', 'teacher']).delete()
    print("✓ Données supprimées")

def create_classes():
    """Create classes (Moroccan System)"""
    print("Création des classes...")
    classes_data = [
        {"name": "2ème Bac SM A", "level": "2ème Bac"},
        {"name": "2ème Bac PC 1", "level": "2ème Bac"},
        {"name": "2ème Bac SVT 1", "level": "2ème Bac"},
        {"name": "1ère Bac Sc 1", "level": "1ère Bac"},
        {"name": "1ère Bac Sc 2", "level": "1ère Bac"},
        {"name": "1ère Bac Eco", "level": "1ère Bac"},
        {"name": "TCSF 1", "level": "Tronc Commun"},
        {"name": "TCSF 2", "level": "Tronc Commun"},
        {"name": "TCL 1", "level": "Tronc Commun"},
        {"name": "3ème Collège 1", "level": "Collège"},
        {"name": "3ème Collège 2", "level": "Collège"},
    ]
    
    saved_classes = []
    for class_data in classes_data:
        c = Classe.objects.create(**class_data)
        saved_classes.append(c)
    
    print(f"✓ {len(saved_classes)} classes créées")
    return saved_classes

def create_subjects():
    """Create subjects"""
    print("Création des matières...")
    subjects_data = [
        {"name": "Mathématiques", "code": "MATH", "coefficient": 7.0, "description": "Analyse, Algèbre et Géométrie"},
        {"name": "Physique-Chimie", "code": "PC", "coefficient": 5.0, "description": "Physique et Chimie"},
        {"name": "SVT", "code": "SVT", "coefficient": 3.0, "description": "Sciences de la Vie et de la Terre"},
        {"name": "Arabe", "code": "AR", "coefficient": 2.0, "description": "Langue Arabe"},
        {"name": "Français", "code": "FR", "coefficient": 4.0, "description": "Langue Française"},
        {"name": "Anglais", "code": "ANG", "coefficient": 2.0, "description": "Langue Anglaise"},
        {"name": "Philosophie", "code": "PHILO", "coefficient": 2.0, "description": "Philosophie"},
        {"name": "Histoire-Géo", "code": "HG", "coefficient": 2.0, "description": "Histoire et Géographie"},
        {"name": "Education Islamique", "code": "EI", "coefficient": 2.0, "description": "Education Islamique"},
        {"name": "EPS", "code": "EPS", "coefficient": 1.0, "description": "Education Physique et Sportive"},
    ]
    
    saved_subjects = []
    for subject_data in subjects_data:
        s = Subject.objects.create(**subject_data)
        saved_subjects.append(s)
    
    print(f"✓ {len(saved_subjects)} matières créées")
    return saved_subjects

def create_teachers():
    """Create teachers with Moroccan names"""
    print("Création des professeurs...")
    teachers_data = [
        {
            "username": "bennani.karim",
            "email": "karim.bennani@ecole.ma",
            "first_name": "Karim",
            "last_name": "Bennani",
            "employee_number": "PROF001",
            "password": "teacher123"
        },
        {
            "username": "alami.fatima",
            "email": "fatima.alami@ecole.ma",
            "first_name": "Fatima",
            "last_name": "Alami",
            "employee_number": "PROF002",
            "password": "teacher123"
        },
        {
            "username": "tazi.youssef",
            "email": "youssef.tazi@ecole.ma",
            "first_name": "Youssef",
            "last_name": "Tazi",
            "employee_number": "PROF003",
            "password": "teacher123"
        },
        {
            "username": "idrissi.khadija",
            "email": "khadija.idrissi@ecole.ma",
            "first_name": "Khadija",
            "last_name": "Idrissi",
            "employee_number": "PROF004",
            "password": "teacher123"
        },
        {
            "username": "mansouri.rachid",
            "email": "rachid.mansouri@ecole.ma",
            "first_name": "Rachid",
            "last_name": "Mansouri",
            "employee_number": "PROF005",
            "password": "teacher123"
        },
        {
            "username": "berrada.samira",
            "email": "samira.berrada@ecole.ma",
            "first_name": "Samira",
            "last_name": "Berrada",
            "employee_number": "PROF006",
            "password": "teacher123"
        },
    ]
    
    teachers = []
    for teacher_data in teachers_data:
        user = User.objects.create_user(
            username=teacher_data["username"],
            email=teacher_data["email"],
            first_name=teacher_data["first_name"],
            last_name=teacher_data["last_name"],
            password=teacher_data["password"],
            user_type='teacher'
        )
        
        teacher = Teacher.objects.create(
            user=user,
            employee_number=teacher_data["employee_number"],
            hire_date=date.today() - timedelta(days=365 * 5)
        )
        teachers.append(teacher)
    
    print(f"✓ {len(teachers)} professeurs créés")
    return teachers

def create_students(classes):
    """Create students with Moroccan names"""
    print("Création des étudiants...")
    students_data = [
        {"first_name": "Sara", "last_name": "Alami", "username": "alami.sara", "class_idx": 0},
        {"first_name": "Mehdi", "last_name": "Benjelloun", "username": "benjelloun.mehdi", "class_idx": 0},
        {"first_name": "Oumaima", "last_name": "Tazi", "username": "tazi.oumaima", "class_idx": 0},
        {"first_name": "Hamza", "last_name": "Berrada", "username": "berrada.hamza", "class_idx": 1},
        {"first_name": "Aya", "last_name": "Chaoui", "username": "chaoui.aya", "class_idx": 1},
        {"first_name": "Omar", "last_name": "Fassi", "username": "fassi.omar", "class_idx": 2},
        {"first_name": "Hiba", "last_name": "El Amrani", "username": "elamrani.hiba", "class_idx": 2},
        {"first_name": "Yassine", "last_name": "Daoudi", "username": "daoudi.yassine", "class_idx": 3},
        {"first_name": "Salma", "last_name": "Jebbar", "username": "jebbar.salma", "class_idx": 3},
        {"first_name": "Amine", "last_name": "Kadiri", "username": "kadiri.amine", "class_idx": 4},
        {"first_name": "Noura", "last_name": "Lahlou", "username": "lahlou.noura", "class_idx": 6},
        {"first_name": "Younes", "last_name": "Mernissi", "username": "mernissi.younes", "class_idx": 6},
    ]
    
    students = []
    for i, student_data in enumerate(students_data):
        user = User.objects.create_user(
            username=student_data["username"],
            email=f"{student_data['username']}@ecole.ma",
            first_name=student_data["first_name"],
            last_name=student_data["last_name"],
            password="student123",
            user_type='student'
        )
        
        student = Student.objects.create(
            user=user,
            student_number=f"MASSAR{2024000+i}",
            classe=classes[student_data["class_idx"]],
            enrollment_date=date.today() - timedelta(days=90)
        )
        students.append(student)
    
    print(f"✓ {len(students)} étudiants créés")
    return students

def assign_teachers2subjects(teachers, subjects, classes):
    """Assign subjects and classes to teachers"""
    print("Attribution des classes et matières...")
    
    # Karim Bennani (Maths)
    teachers[0].subjects.add(subjects[0]) # Maths
    teachers[0].classes.add(*classes[0:5]) # Bac classes
    
    # Fatima Alami (PC)
    teachers[1].subjects.add(subjects[1]) # PC
    teachers[1].classes.add(*classes[0:5])
    
    # Youssef Tazi (SVT)
    teachers[2].subjects.add(subjects[2]) # SVT
    teachers[2].classes.add(classes[2], classes[3], classes[4], classes[6])
    
    # Khadija Idrissi (Français & Arabe)
    teachers[3].subjects.add(subjects[3], subjects[4]) # Arabe, FR
    teachers[3].classes.add(*classes[0:8])
    
    # Rachid Mansouri (HG & Philo)
    teachers[4].subjects.add(subjects[6], subjects[7]) # HG, Philo
    teachers[4].classes.add(*classes[0:8])
    
    # Samira Berrada (Anglais)
    teachers[5].subjects.add(subjects[5]) # Anglais
    teachers[5].classes.add(*classes)
    
    print("✓ Professeurs assignés")

def create_activity(students, teachers, subjects):
    """Create grades and absences"""
    print("Création de l'activité (Notes & Absences)...")
    
    # Notes pour Sara Alami (2ème Bac SM)
    sara = students[0]
    Grade.objects.create(student=sara, teacher=teachers[0], subject=subjects[0], value=18.5, max_value=20, evaluation_type="Devoir Surveillé 1", date=date.today()-timedelta(days=20))
    Grade.objects.create(student=sara, teacher=teachers[0], subject=subjects[0], value=17.0, max_value=20, evaluation_type="Devoir Surveillé 2")
    Grade.objects.create(student=sara, teacher=teachers[1], subject=subjects[1], value=16.5, max_value=20, evaluation_type="TP Chimie")
    Grade.objects.create(student=sara, teacher=teachers[3], subject=subjects[4], value=15.0, max_value=20, evaluation_type="Production Écrite")
    
    # Notes pour Mehdi
    mehdi = students[1]
    Grade.objects.create(student=mehdi, teacher=teachers[0], subject=subjects[0], value=14.5, max_value=20, evaluation_type="Devoir Surveillé 1")
    Grade.objects.create(student=mehdi, teacher=teachers[1], subject=subjects[1], value=15.0, max_value=20, evaluation_type="TP Physique")
    
    # Absences
    Absence.objects.create(student=sara, teacher=teachers[5], subject=subjects[5], date=date.today()-timedelta(days=5), status="justified", justification="Rendez-vous médical")
    Absence.objects.create(student=mehdi, teacher=teachers[0], subject=subjects[0], date=date.today()-timedelta(days=2), status="late", justification="Retard transport")
    
    print("✓ Activité créée")

def create_schedules_sample(teachers, subjects, classes):
    """Create a sample schedule for 2ème Bac SM (Class 0)"""
    print("Création de l'emploi du temps...")
    
    c = classes[0] # 2ème Bac SM
    
    # Lundi
    Schedule.objects.create(day="Lundi", start_time="08:00", end_time="10:00", teacher=teachers[0], subject=subjects[0], classe=c, room="Salle 1") # Maths
    Schedule.objects.create(day="Lundi", start_time="10:00", end_time="12:00", teacher=teachers[1], subject=subjects[1], classe=c, room="Labo 1") # PC
    
    # Mardi
    Schedule.objects.create(day="Mardi", start_time="08:00", end_time="10:00", teacher=teachers[3], subject=subjects[4], classe=c, room="Salle 2") # FR
    Schedule.objects.create(day="Mardi", start_time="10:00", end_time="12:00", teacher=teachers[5], subject=subjects[5], classe=c, room="Salle 3") # Anglais
    Schedule.objects.create(day="Mardi", start_time="14:00", end_time="16:00", teacher=teachers[0], subject=subjects[0], classe=c, room="Salle 1") # Maths
    
    # Mercredi
    Schedule.objects.create(day="Mercredi", start_time="08:00", end_time="12:00", teacher=teachers[1], subject=subjects[1], classe=c, room="Labo 1") # PC TP
    
    # Jeudi
    Schedule.objects.create(day="Jeudi", start_time="08:00", end_time="10:00", teacher=teachers[4], subject=subjects[6], classe=c, room="Salle 4") # Philo
    
    print("✓ Emploi du temps créé")

def main():
    print("🇲🇦 Initialisation des données (Contexte Maroc) 🇲🇦")
    print("=" * 50)
    try:
        clear_data()
        classes = create_classes()
        subjects = create_subjects()
        teachers = create_teachers()
        students = create_students(classes)
        assign_teachers2subjects(teachers, subjects, classes)
        create_activity(students, teachers, subjects)
        create_schedules_sample(teachers, subjects, classes)
        
        print("=" * 50)
        print("✅ Données générées avec succès !")
        print("\n🔑 Identifiants de connexion :")
        print("   • Admin : admin / admin123")
        print("   • Prof  : bennani.karim / teacher123")
        print("   • Elève : alami.sara / student123")
        
    except Exception as e:
        print(f"❌ Erreur : {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()
