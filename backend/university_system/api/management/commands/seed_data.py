import random
from datetime import date, timedelta
from django.core.management.base import BaseCommand
from api.models import Student, Course, Enrollment

class Command(BaseCommand):
    help = 'Seed the database with sample Students, Courses, and Enrollments (Kenyan names)'

    def handle(self, *args, **kwargs):
        self.stdout.write('Seeding database...')

        # Clear old data
        Enrollment.objects.all().delete()
        Student.objects.all().delete()
        Course.objects.all().delete()

        # --- Kenyan student names ---
        students_data = [
            ("Kevin", "Mwangi"),
            ("Faith", "Wanjiku"),
            ("Brian", "Otieno"),
            ("Aisha", "Njeri"),
            ("Eric", "Kamau"),
            ("Mary", "Chebet"),
            ("Peter", "Ochieng"),
            ("Grace", "Achieng"),
            ("Daniel", "Mutua"),
            ("Cynthia", "Adhiambo"),
            ("Michael", "Muthoni"),
            ("Esther", "Chepkemoi"),
            ("David", "Kiptoo"),
            ("Susan", "Wambui"),
            ("Paul", "Njoroge"),
            ("Joyce", "Cherono"),
            ("Samuel", "Okoth"),
            ("Hannah", "Nyambura"),
            ("John", "Kiplagat"),
            ("Ruth", "Jepkosgei"),
            ("Peter", "Onyango"),
            ("Agnes", "Kipruto"),
            ("Brian", "Kipkemoi"),
            ("Mercy", "Jepchumba"),
            ("Victor", "Kamotho"),
            ("Alice", "Cheruiyot"),
            ("Mark", "Kosgei"),
            ("Lydia", "Kiplagat"),
            ("Kevin", "Sang"),
            ("Sheila", "Langat"),
        ]

        # --- Create Students ---
        students = []
        for i, (first, last) in enumerate(students_data, start=1):
            student = Student.objects.create(
                student_id=f"S{i:03d}",
                first_name=first,
                last_name=last,
                email=f"{first.lower()}.{last.lower()}@university.com",
                phone=f"07123456{i:02d}",
                date_of_birth=date.today() - timedelta(days=365*20 + i),
                gender=random.choice(['M', 'F']),
                address=f"{i} University Street, Nairobi",
            )
            students.append(student)
        self.stdout.write(f"Created {len(students)} students")

        # --- Create Courses ---
        courses_data = [
            ("CS101", "Intro to Computer Science"),
            ("MATH101", "Calculus I"),
            ("ENG101", "English Literature"),
            ("PHY101", "Physics I"),
            ("CHEM101", "Chemistry I"),
        ]
        courses = []
        for code, name in courses_data:
            course = Course.objects.create(
                course_code=code,
                course_name=name,
                description=f"This is {name}",
                credits=random.randint(2, 5),
                instructor=f"Dr. {name.split()[0]}",
                semester="Semester 1",
                max_students=30
            )
            courses.append(course)
        self.stdout.write(f"Created {len(courses)} courses")

        # --- Create Enrollments ---
        enrollments_count = 0
        for student in students:
            selected_courses = random.sample(courses, k=3)  # Each student enrolls in 3 courses
            for course in selected_courses:
                Enrollment.objects.create(
                    student=student,
                    course=course,
                    status=random.choice(['enrolled', 'completed']),
                    grade=random.choice(['A', 'B', 'C', 'D', 'F', None])
                )
                enrollments_count += 1

        self.stdout.write(f"Created {enrollments_count} enrollments")
        self.stdout.write(self.style.SUCCESS('Seeding completed successfully!'))
