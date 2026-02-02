<template>
  <div class="enrollments">
    <h1>Enrollments</h1>
    <table>
      <thead>
        <tr>
          <th>Student</th>
          <th>Course</th>
          <th>Date</th>
          <th>Status</th>
          <th>Grade</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="enroll in enrollments" :key="enroll.id">
          <td>{{ enroll.student_name }}</td>
          <td>{{ enroll.course_name }}</td>
          <td>{{ enroll.enrollment_date }}</td>
          <td>{{ enroll.status }}</td>
          <td>{{ enroll.grade || '-' }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import { enrollmentAPI } from '@/services/api'

const enrollments = ref([])

onMounted(async () => {
  const res = await enrollmentAPI.getAll()
  enrollments.value = res.data
})
</script>

<style scoped>
.enrollments {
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
