<template>
   <nav class="navbar navbar-expand-lg bg-body-tertiary">
  <div class="container-fluid">
    <a class="navbar-brand" href="/">Quiz Mania</a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNavAltMarkup" aria-controls="navbarNavAltMarkup" aria-expanded="false" aria-label="Toggle navigation">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="navbarNavAltMarkup">
      <div class="navbar-nav" >
        <a class="nav-link active" aria-current="page" href="/admin/home">Subjects</a>
        <a class="nav-link active" aria-current="page" href="/admin/quizzes">Quizzes</a>
        <!-- <a class="nav-link active" aria-current="page" href="/admin/questions">Manage Subjects</a> -->
        <a class="nav-link active" aria-current="page" href="/admin/summary">Summary</a>
        
      </div>
    </div>
  </div>
</nav>
  </template>
  
<script >
  export default {
    name: "AdminNavbar",
    methods: {
      logout() {
        // Clear token and redirect to login
        localStorage.removeItem("token");
        this.$router.push("/login");
      }
    }
  };
  </script>
  
  <style scoped>
  .admin-navbar {
    background: #333;
    color: white;
    padding: 10px;
  }
  .admin-navbar ul {
    list-style: none;
    display: flex;
    gap: 20px;
  }
  .admin-navbar a {
    color: white;
    text-decoration: none;
  }
  </style>
  