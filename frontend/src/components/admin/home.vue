<template>
    <AdminNavbar/>
    <hr>
  <div class="card text-center">
  <div class="card-header">
    Featured
  </div>
  <div class="card-body">
    <h5 class="card-title">Manage Your Users</h5>
    <!-- <p class="card-text">Keep it up, and continue learnign with quiz mania.</p> -->
    <a href="/user/login" class="btn btn-primary">Manage Users</a>
  </div>
  <div class="card-footer text-body-secondary">
    
  </div>
</div>
<hr>
<div class="card text-center">
  <div class="card-header">
    Featured
  </div>
  <div class="card-body">
    <h5 class="card-title">Manage Your Quizzes</h5>
    <!-- <p class="card-text">For Starting quiz practice make your Quiz Mania Account.</p> -->
    <a href="/user/signup" class="btn btn-primary">Manage Quizzes</a>
  </div>
  <div class="card-footer text-body-secondary">

  </div>
</div>
<hr>
<div class="card text-center">
  <div class="card-header">
    Featured
  </div>
  <div class="card-body">
    <h5 class="card-title">Manage your subjects</h5>
    <!-- <p class="card-text">Manage your Quiz Mania Plateform.</p> -->
    <a href="/admin/login" class="btn btn-primary">Manage Your Subjects</a>
  </div>
  <div class="card-footer text-body-secondary">
  </div>
</div>
</template>

<script>
  import AdminNavbar from './navbar.vue'
  export default {
    name:"admin_home",
    components:{ 
      AdminNavbar,
    },
    data() {
      return {
        data: [],
      };
    },
    mounted() {
      this.fetchSubjects();
    },
    methods: {
      async fetchSubjects() {
        try {
          const response = await fetch("http://127.0.0.1:5000/admin/summary");
          if (!response.ok) {
            throw new Error("Failed to fetch subjects");
          }
          this.data = await response.json();
        } catch (error) {
          console.error("Error fetching subjects:", error);
        }
      },
    },
  };
  </script>

<style>

</style>