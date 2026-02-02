import { createRouter, createWebHistory } from 'vue-router'
import Dashboard from '../views/Dashboard.vue'
import Students from '../views/Students.vue'
import Courses from '../views/Courses.vue'
import Enrollments from '../views/Enrollments.vue'

const routes = [
  {
    path: '/',
    name: 'Dashboard',
    component: Dashboard
  },
  {
    path: '/students',
    name: 'Students',
    component: Students
  },
  {
    path: '/courses',
    name: 'Courses',
    component: Courses
  },
  {
    path: '/enrollments',
    name: 'Enrollments',
    component: Enrollments
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router