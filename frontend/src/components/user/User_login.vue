<template>
  <Navbar/>
  <h3>Enter your Credential for Login</h3>
  <div class="form" >
    <form @submit.prevent="login">
    <div class="mb-3" >
    <label for="u_mail" class="form-label">Email</label>
    <input type="text" v-model="user.u_mail" class="form-control" placeholder="Registered E-mail ID">
    </div>
    <div class="mb-3">
    <label for="u_password" class="form-label">Password</label>
    <input type="password" v-model="user.u_password" class="form-control" id="u_password" placeholder="password">
    </div>
     <div class="d-flex  justify-content-center mt-3"> 
        <button type="submit" class="btn btn-primary">Login</button>
      </div>
  </form>
  </div>
</template>
  
  
  



<script>
import Navbar from './navbar.vue'
export default {
    name:"user_login",
    components:{
      Navbar,
    },
    data(){
      return{
      user:{
        u_mail:'',
        u_password:'',
        u_id:''
      }
    };
  },
  methods:{
    async login(){
      try {
        const response = await fetch(`http://127.0.0.1:5000/user/login`,{
          method:"POST",
          headers:{"Content-Type":"application/json"},
          body: JSON.stringify(this.user),
        });
        if (!response.ok){throw new Error(`Error : ${response.statusText}`)}
        alert("You have Logged in Successfully");
        const data = await response.json();   
        this.user.u_id=data.u_id;
        this.$router.push(`/user/${this.user.u_id}/home`);
      }
      catch(error){
          console.error("Failed to login",error);
          alert("Failed to Login")
      }
    }
  }


}
</script>

<style>

</style>