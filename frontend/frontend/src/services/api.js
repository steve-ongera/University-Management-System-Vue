import axios from 'axios'

const API_URL = 'http://localhost:8000/api'

const api = axios.create({
  baseURL: API_URL,
  headers: {
    'Content-Type': 'application/json',
  },
})

// Students API
export const studentAPI = {
  getAll: (params) => api.get('/students/', { params }),
  getById: (id) => api.get(`/students/${id}/`),
  create: (data) => api.post('/students/', data),
  update: (id, data) => api.put(`/students/${id}/`, data),
  delete: (id) => api.delete(`/students/${id}/`),
  getEnrollments: (id) => api.get(`/students/${id}/enrollments/`),
}

// Courses API
export const courseAPI = {
  getAll: (params) => api.get('/courses/', { params }),
  getById: (id) => api.get(`/courses/${id}/`),
  create: (data) => api.post('/courses/', data),
  update: (id, data) => api.put(`/courses/${id}/`, data),
  delete: (id) => api.delete(`/courses/${id}/`),
  getEnrollments: (id) => api.get(`/courses/${id}/enrollments/`),
  getStatistics: () => api.get('/courses/statistics/'),
}

// Enrollments API
export const enrollmentAPI = {
  getAll: (params) => api.get('/enrollments/', { params }),
  getById: (id) => api.get(`/enrollments/${id}/`),
  create: (data) => api.post('/enrollments/', data),
  update: (id, data) => api.put(`/enrollments/${id}/`, data),
  delete: (id) => api.delete(`/enrollments/${id}/`),
  complete: (id) => api.post(`/enrollments/${id}/complete/`),
  drop: (id) => api.post(`/enrollments/${id}/drop/`),
  assignGrade: (id, grade) => api.post(`/enrollments/${id}/assign_grade/`, { grade }),
}

export default api