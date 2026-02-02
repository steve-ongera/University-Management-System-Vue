# University Management System

A full-stack University Management System built with Django REST Framework (Backend) and Vue.js (Frontend).

## 📋 Features

### Models
1. **Students** - Student information management
2. **Courses** - Course catalog and management
3. **Enrollments** - Student-course enrollment tracking

### Functionality
- ✅ CRUD operations for Students, Courses, and Enrollments
- ✅ Search and filter capabilities
- ✅ Student course enrollment management
- ✅ Grade assignment
- ✅ Course capacity management
- ✅ Statistics dashboard
- ✅ RESTful API
- ✅ Professional UI with modern design

## 🛠️ Tech Stack

**Backend:**
- Django 4.2.7
- Django REST Framework 3.14.0
- Django CORS Headers
- SQLite Database

**Frontend:**
- Vue.js 3.3.4
- Vue Router 4.2.5
- Pinia 2.1.7
- Axios 1.6.2
- Vite 5.0.0

## 📁 Project Structure

```
university_system/
├── backend/                    # Django Backend
│   ├── university_system/      # Project settings
│   │   ├── settings.py
│   │   ├── urls.py
│   │   ├── wsgi.py
│   │   └── asgi.py
│   ├── api/                    # API app
│   │   ├── models.py          # Data models
│   │   ├── serializers.py     # DRF serializers
│   │   ├── views.py           # API views
│   │   └── admin.py           # Admin configuration
│   ├── manage.py
│   └── requirements.txt
│
└── frontend/                   # Vue.js Frontend
    ├── src/
    │   ├── components/        # Reusable components
    │   │   ├── Navbar.vue
    │   │   └── Sidebar.vue
    │   ├── views/             # Page components
    │   │   ├── Dashboard.vue
    │   │   ├── Students.vue
    │   │   ├── Courses.vue
    │   │   └── Enrollments.vue
    │   ├── router/            # Vue Router
    │   │   └── index.js
    │   ├── services/          # API services
    │   │   └── api.js
    │   ├── styles/            # Global styles
    │   │   └── main.css
    │   ├── App.vue
    │   └── main.js
    ├── index.html
    ├── package.json
    └── vite.config.js
```

## 🚀 Setup Instructions

### Backend Setup

1. **Navigate to backend directory:**
```bash
cd backend
```

2. **Create virtual environment:**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies:**
```bash
pip install -r requirements.txt
```

4. **Run migrations:**
```bash
python manage.py makemigrations
python manage.py migrate
```

5. **Create superuser (optional):**
```bash
python manage.py createsuperuser
```

6. **Run development server:**
```bash
python manage.py runserver
```

Backend will be available at: `http://localhost:8000`
Admin panel at: `http://localhost:8000/admin`

### Frontend Setup

1. **Navigate to frontend directory:**
```bash
cd frontend
```

2. **Install dependencies:**
```bash
npm install
```

3. **Run development server:**
```bash
npm run dev
```

Frontend will be available at: `http://localhost:5173`

## 📡 API Endpoints

### Students
- `GET /api/students/` - List all students
- `POST /api/students/` - Create new student
- `GET /api/students/{id}/` - Get student details
- `PUT /api/students/{id}/` - Update student
- `DELETE /api/students/{id}/` - Delete student
- `GET /api/students/{id}/enrollments/` - Get student enrollments

### Courses
- `GET /api/courses/` - List all courses
- `POST /api/courses/` - Create new course
- `GET /api/courses/{id}/` - Get course details
- `PUT /api/courses/{id}/` - Update course
- `DELETE /api/courses/{id}/` - Delete course
- `GET /api/courses/{id}/enrollments/` - Get course enrollments
- `GET /api/courses/statistics/` - Get course statistics

### Enrollments
- `GET /api/enrollments/` - List all enrollments
- `POST /api/enrollments/` - Create new enrollment
- `GET /api/enrollments/{id}/` - Get enrollment details
- `PUT /api/enrollments/{id}/` - Update enrollment
- `DELETE /api/enrollments/{id}/` - Delete enrollment
- `POST /api/enrollments/{id}/complete/` - Mark as completed
- `POST /api/enrollments/{id}/drop/` - Drop course
- `POST /api/enrollments/{id}/assign_grade/` - Assign grade

## 🎨 Features in Detail

### Student Management
- Add, edit, and delete students
- Search students by name, ID, or email
- View student enrollment history
- Track student status (active/inactive)

### Course Management
- Create and manage courses
- Set course capacity
- Track enrolled students
- View available seats
- Filter by semester

### Enrollment Management
- Enroll students in courses
- Track enrollment status
- Assign grades
- Drop courses
- View enrollment history

### Dashboard
- Total students count
- Total courses count
- Active enrollments
- Quick statistics

## 🔧 API Query Parameters

### Students
- `?search=<query>` - Search by student ID, name, or email
- `?is_active=true/false` - Filter by active status

### Courses
- `?search=<query>` - Search by course code, name, or instructor
- `?semester=<semester>` - Filter by semester
- `?is_active=true/false` - Filter by active status

### Enrollments
- `?student=<id>` - Filter by student
- `?course=<id>` - Filter by course
- `?status=<status>` - Filter by status

## 📝 Sample Data

### Create Student (POST /api/students/)
```json
{
  "student_id": "STU001",
  "first_name": "John",
  "last_name": "Doe",
  "email": "john.doe@university.edu",
  "phone": "+1234567890",
  "date_of_birth": "2000-01-15",
  "gender": "M",
  "address": "123 Main St, City, Country"
}
```

### Create Course (POST /api/courses/)
```json
{
  "course_code": "CS101",
  "course_name": "Introduction to Computer Science",
  "description": "Fundamentals of programming and computer science",
  "credits": 3,
  "instructor": "Dr. Smith",
  "semester": "Fall 2024",
  "max_students": 30
}
```

### Create Enrollment (POST /api/enrollments/)
```json
{
  "student": 1,
  "course": 1
}
```

## 🎯 Future Enhancements

- [ ] User authentication and authorization
- [ ] Student/Teacher role-based access
- [ ] Attendance tracking
- [ ] Grade point average calculation
- [ ] Course prerequisites
- [ ] Email notifications
- [ ] PDF report generation
- [ ] Advanced analytics
- [ ] Mobile responsive design improvements

## 📄 License

This project is for educational purposes.

## 👥 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 🐛 Known Issues

None at the moment. Please report any issues you find.

## 📞 Support

For support, email support@university.edu or create an issue in the repository.