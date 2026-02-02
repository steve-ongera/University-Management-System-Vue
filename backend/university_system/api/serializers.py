from rest_framework import serializers
from .models import Student, Course, Enrollment


class StudentSerializer(serializers.ModelSerializer):
    """Serializer for Student model"""
    full_name = serializers.ReadOnlyField()
    age = serializers.SerializerMethodField()
    
    class Meta:
        model = Student
        fields = [
            'id', 'student_id', 'first_name', 'last_name', 'full_name',
            'email', 'phone', 'date_of_birth', 'age', 'gender', 
            'address', 'enrollment_date', 'is_active'
        ]
    
    def get_age(self, obj):
        from datetime import date
        today = date.today()
        return today.year - obj.date_of_birth.year - (
            (today.month, today.day) < (obj.date_of_birth.month, obj.date_of_birth.day)
        )


class CourseSerializer(serializers.ModelSerializer):
    """Serializer for Course model"""
    enrolled_count = serializers.ReadOnlyField()
    available_seats = serializers.ReadOnlyField()
    
    class Meta:
        model = Course
        fields = [
            'id', 'course_code', 'course_name', 'description', 
            'credits', 'instructor', 'semester', 'max_students',
            'enrolled_count', 'available_seats', 'is_active', 'created_at'
        ]


class EnrollmentSerializer(serializers.ModelSerializer):
    """Serializer for Enrollment model"""
    student_name = serializers.CharField(source='student.full_name', read_only=True)
    student_id_number = serializers.CharField(source='student.student_id', read_only=True)
    course_name = serializers.CharField(source='course.course_name', read_only=True)
    course_code = serializers.CharField(source='course.course_code', read_only=True)
    
    class Meta:
        model = Enrollment
        fields = [
            'id', 'student', 'student_name', 'student_id_number',
            'course', 'course_name', 'course_code',
            'enrollment_date', 'status', 'grade'
        ]
    
    def validate(self, data):
        """Validate enrollment"""
        student = data.get('student')
        course = data.get('course')
        
        # Check if course is full
        if course.enrolled_count >= course.max_students:
            raise serializers.ValidationError("Course is full. No seats available.")
        
        # Check if student is already enrolled
        if Enrollment.objects.filter(student=student, course=course).exists():
            raise serializers.ValidationError("Student is already enrolled in this course.")
        
        return data


class EnrollmentDetailSerializer(serializers.ModelSerializer):
    """Detailed serializer for Enrollment with full student and course info"""
    student = StudentSerializer(read_only=True)
    course = CourseSerializer(read_only=True)
    
    class Meta:
        model = Enrollment
        fields = ['id', 'student', 'course', 'enrollment_date', 'status', 'grade']