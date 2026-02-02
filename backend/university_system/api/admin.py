from django.contrib import admin
from .models import Student, Course, Enrollment


@admin.register(Student)
class StudentAdmin(admin.ModelAdmin):
    list_display = ['student_id', 'full_name', 'email', 'phone', 'enrollment_date', 'is_active']
    list_filter = ['is_active', 'gender', 'enrollment_date']
    search_fields = ['student_id', 'first_name', 'last_name', 'email']
    list_per_page = 20


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['course_code', 'course_name', 'instructor', 'credits', 'semester', 'enrolled_count', 'available_seats', 'is_active']
    list_filter = ['is_active', 'semester', 'credits']
    search_fields = ['course_code', 'course_name', 'instructor']
    list_per_page = 20


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'status', 'grade', 'enrollment_date']
    list_filter = ['status', 'grade', 'enrollment_date']
    search_fields = ['student__first_name', 'student__last_name', 'course__course_code', 'course__course_name']
    list_per_page = 20
    autocomplete_fields = ['student', 'course']