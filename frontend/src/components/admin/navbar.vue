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

        <div v-if="showSearch" class="search-container">
          <input type="text" v-model="searchQuery"  @input="updateSearch"  placeholder="Search..." class="form-control"/>
        </div>

        <button class="btn btn-outline-danger" align="right" @click="logout">Logout</button>
        
      </div>
    </div>
  </div>
</nav>
  </template>
  
<script >
  export default {
    props: { page: String, },
    data() { return { searchQuery: ""}},
    name: "AdminNavbar",
    methods: {
      logout() {
        localStorage.removeItem("token");
        this.$router.push("/admin/login");
      },
      updateSearch() {
      this.$emit("search", this.searchQuery);
    },
    },
    computed: {
    showSearch() {
      return ["home", "quizzes"].includes(this.page);
        },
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
  