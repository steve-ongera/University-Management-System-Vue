<template>
  <div class="courses">
    <h1>Courses</h1>
    <table>
      <thead>
        <tr>
          <th>Code</th>
          <th>Name</th>
          <th>Credits</th>
          <th>Instructor</th>
          <th>Semester</th>
          <th>Seats</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="course in courses" :key="course.id">
          <td>{{ course.course_code }}</td>
          <td>{{ course.course_name }}</td>
          <td>{{ course.credits }}</td>
          <td>{{ course.instructor }}</td>
          <td>{{ course.semester }}</td>
          <td>{{ course.available_seats }}/{{ course.max_students }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { courseAPI } from '@/services/api'

const courses = ref([])

onMounted(async () => {
  const res = await courseAPI.getAll()
  courses.value = res.data
})
</script>

<style scoped>
.courses {
  padding: 20px;
}
table {
  width: 100%;
  border-collapse: collapse;
}
th, td {
  border: 1px solid #ccc;
  padding: 8px;
  text-align: left;
}
</style>
