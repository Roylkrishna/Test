<template>
<nav class="navbar navbar-expand-lg bg-body-tertiary">
  <div class="container-fluid">
    <a class="navbar-brand" href="/">Quiz Mania | Admin Login </a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNavAltMarkup" aria-controls="navbarNavAltMarkup" aria-expanded="false" aria-label="Toggle navigation">
      <span class="navbar-toggler-icon"></span>
    </button>
    </div>
</nav>
<h1>Login as Admin</h1>


    <div class="form">
  <form @submit.prevent="admin_login">
   <div class="mb-3">
     <label for="username" class="form-label">Username</label>
     <input v-model="username" id="username" type="text" class="form-control" placeholder="username">
   </div>
   <div class="mb-3">
     <label for="password" class="form-label">Password</label>
     <input v-model="password" type="password" class="form-control" id="password" placeholder="password">
   </div>
   <div class="mb-3 form-check">
     <!-- <input type="checkbox" class="form-check-input" id="exampleCheck1">
     <label class="form-check-label" for="exampleCheck1">Check me out</label> -->
   </div>
   <div class="d-flex justify-content-center mt-3">
            <button type="submit" class="btn btn-primary">Login</button>
    </div>
  </form>
 </div>
 </template>
 
 <script>
 
 export default {
     name:"admin_login",
     data() {return{"username":"","password":""};},
     methods: {
    async admin_login() {
      try {
        const response = await fetch("http://127.0.0.1:5000/admin/login", {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ username: this.username, password: this.password })
        });

        if (!response.ok) {
          throw new Error("Login failed!");
        }

        const data = await response.json();
        console.log("Login Successful:", data);
        alert("Login Successful");
        this.$router.push("/admin/home");
        
        
      } catch (error) {
        console.error("Error:", error);
      }
    }
  }
};
 </script>
 
 <style>
 
 </style>