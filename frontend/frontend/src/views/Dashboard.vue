<template>
  <div class="dashboard">
    <h1>Dashboard</h1>
    <div class="stats">
      <p>Total Students: {{ totalStudents }}</p>
      <p>Total Courses: {{ totalCourses }}</p>
      <p>Total Enrollments: {{ totalEnrollments }}</p>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { studentAPI, courseAPI, enrollmentAPI } from '@/services/api'

const totalStudents = ref(0)
const totalCourses = ref(0)
const totalEnrollments = ref(0)

onMounted(async () => {
  const students = await studentAPI.getAll()
  const courses = await courseAPI.getAll()
  const enrollments = await enrollmentAPI.getAll()

  totalStudents.value = students.data.length
  totalCourses.value = courses.data.length
  totalEnrollments.value = enrollments.data.length
})
</script>

<style scoped>
.dashboard {
  padding: 20px;
}
.stats p {
  font-size: 1.2em;
  margin: 5px 0;
}
</style>
