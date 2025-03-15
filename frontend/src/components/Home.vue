<template>
  <router-view/>
  <nav class="navbar navbar-expand-lg bg-body-tertiary">
  <div class="container-fluid">
    <a class="navbar-brand" href="/">Quiz Mania</a>
    <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navbarNavAltMarkup" aria-controls="navbarNavAltMarkup" aria-expanded="false" aria-label="Toggle navigation">
      <span class="navbar-toggler-icon"></span>
    </button>
    <div class="collapse navbar-collapse" id="navbarNavAltMarkup">
      <div class="navbar-nav">
        <a class="nav-link active" aria-current="page" href="/user/login">User Login</a>
        <a class="nav-link active" aria-current="page" href="user/signup">User Sign up</a>
        <a class="nav-link active" aria-current="page" href="/admin/login">Admin Login</a>
        
      </div>
    </div>
  </div>
</nav>
  <h1 align="center"> Welcome to Quiz Mania.</h1>
  <div class="card text-center">
  <div class="card-header">
  </div>
  <div class="card-body">
    <h5 class="card-title">Continue Your Quiz Practice</h5>
    <p class="card-text">Keep it up, and continue learnign with quiz mania.</p>
    <a href="/user/login" class="btn btn-primary">User Login</a>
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
    <h5 class="card-title">Start your Quiz Journey with Quiz Maina.</h5>
    <p class="card-text">For Starting quiz practice make your Quiz Mania Account.</p>
    <a href="/user/signup" class="btn btn-primary">User Signup</a>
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
    <h5 class="card-title">Admin</h5>
    <p class="card-text">Manage your Quiz Mania Plateform.</p>
    <a href="/admin/login" class="btn btn-primary">Admin Login</a>
  </div>
  <div class="card-footer text-body-secondary">
  </div>
</div>
</template>

<script>
export default {
    name:"home",
    data(){
      return{subjects:[]};
    },
    mounted(){this.fetchsubjects();},
    methods:{
      async fetchsubjects(){
        try{
          const response=await fetch("http://127.0.0.1:5000/admin/subjects");
          if (!response.ok){throw new error("Failed to fetch Subjects");}
          this.subjects=await response.json()
        } catch (error){
          console.error("Error in fetching Subjects", error)
        }
      },

    },
  };
</script>

<style>
.form{
  margin-left: 20px;
  width: 30%;
}
.b1{
  align-self: center;
}
</style>