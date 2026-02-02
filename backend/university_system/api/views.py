from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import Student, Course, Enrollment
from .serializers import (
    StudentSerializer, 
    CourseSerializer, 
    EnrollmentSerializer,
    EnrollmentDetailSerializer
)


class StudentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Student model
    Provides CRUD operations and search functionality
    """
    queryset = Student.objects.all()
    serializer_class = StudentSerializer
    
    def get_queryset(self):
        queryset = Student.objects.all()
        
        # Search functionality
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(student_id__icontains=search) |
                Q(first_name__icontains=search) |
                Q(last_name__icontains=search) |
                Q(email__icontains=search)
            )
        
        # Filter by active status
        is_active = self.request.query_params.get('is_active', None)
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        return queryset
    
    @action(detail=True, methods=['get'])
    def enrollments(self, request, pk=None):
        """Get all enrollments for a specific student"""
        student = self.get_object()
        enrollments = student.enrollments.all()
        serializer = EnrollmentDetailSerializer(enrollments, many=True)
        return Response(serializer.data)


class CourseViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Course model
    Provides CRUD operations and search functionality
    """
    queryset = Course.objects.all()
    serializer_class = CourseSerializer
    
    def get_queryset(self):
        queryset = Course.objects.all()
        
        # Search functionality
        search = self.request.query_params.get('search', None)
        if search:
            queryset = queryset.filter(
                Q(course_code__icontains=search) |
                Q(course_name__icontains=search) |
                Q(instructor__icontains=search)
            )
        
        # Filter by semester
        semester = self.request.query_params.get('semester', None)
        if semester:
            queryset = queryset.filter(semester=semester)
        
        # Filter by active status
        is_active = self.request.query_params.get('is_active', None)
        if is_active is not None:
            queryset = queryset.filter(is_active=is_active.lower() == 'true')
        
        return queryset
    
    @action(detail=True, methods=['get'])
    def enrollments(self, request, pk=None):
        """Get all enrollments for a specific course"""
        course = self.get_object()
        enrollments = course.enrollments.all()
        serializer = EnrollmentDetailSerializer(enrollments, many=True)
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def statistics(self, request):
        """Get course statistics"""
        total_courses = Course.objects.filter(is_active=True).count()
        total_enrollments = Enrollment.objects.filter(status='enrolled').count()
        
        return Response({
            'total_courses': total_courses,
            'total_enrollments': total_enrollments,
            'average_enrollment': total_enrollments / total_courses if total_courses > 0 else 0
        })


class EnrollmentViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Enrollment model
    Handles student course enrollments
    """
    queryset = Enrollment.objects.all()
    serializer_class = EnrollmentSerializer
    
    def get_queryset(self):
        queryset = Enrollment.objects.all()
        
        # Filter by student
        student_id = self.request.query_params.get('student', None)
        if student_id:
            queryset = queryset.filter(student_id=student_id)
        
        # Filter by course
        course_id = self.request.query_params.get('course', None)
        if course_id:
            queryset = queryset.filter(course_id=course_id)
        
        # Filter by status
        status = self.request.query_params.get('status', None)
        if status:
            queryset = queryset.filter(status=status)
        
        return queryset
    
    def get_serializer_class(self):
        """Use detailed serializer for list and retrieve"""
        if self.action in ['list', 'retrieve']:
            return EnrollmentDetailSerializer
        return EnrollmentSerializer
    
    @action(detail=True, methods=['post'])
    def complete(self, request, pk=None):
        """Mark enrollment as completed"""
        enrollment = self.get_object()
        enrollment.status = 'completed'
        enrollment.save()
        serializer = self.get_serializer(enrollment)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def drop(self, request, pk=None):
        """Drop a course"""
        enrollment = self.get_object()
        enrollment.status = 'dropped'
        enrollment.grade = 'W'
        enrollment.save()
        serializer = self.get_serializer(enrollment)
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def assign_grade(self, request, pk=None):
        """Assign grade to enrollment"""
        enrollment = self.get_object()
        grade = request.data.get('grade')
        
        if not grade:
            return Response(
                {'error': 'Grade is required'}, 
                status=status.HTTP_400_BAD_REQUEST
            )
        
        enrollment.grade = grade
        if grade in ['A', 'B', 'C', 'D']:
            enrollment.status = 'completed'
        elif grade == 'F':
            enrollment.status = 'failed'
        
        enrollment.save()
        serializer = self.get_serializer(enrollment)
        return Response(serializer.data)