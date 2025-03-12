<template>
    <div class="adminSummary">
      <AdminNavbar />
      <h1>This is Admin Summary Page</h1>
      <ul>
          <h1>Total Users : {{ data.user }}</h1>
          <h1>Total Subjects : {{ data.subjects }}</h1>
          <h1>Total Chapters : {{ data.chapters }}</h1>
          <h1>Total Quizzes : {{ data.quizzes }}</h1>
          <h1>Total Questions : {{ data.questions }}</h1>
      </ul>
    </div>
  </template>
  
  <script>
  import AdminNavbar from './navbar.vue'
  export default {
    name:"admin_summary",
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
.adminSummary{
  /* display: flex; */
  flex-direction: column;
  width: 100%;
}
  /* Add your styles here */
  </style>
  