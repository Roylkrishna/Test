<template>
  <navbar/>
  <h3>Create a New Account</h3>
   <div class="form">
    <form @submit.prevent="signUp">
  <div class="mb-3">
    <label for="u_mail" class="form-label">Email ID</label>
    <input type="text" v-model="user.u_mail" class="form-control" placeholder="Enter your Email ID" required>
  </div>
  <div class="mb-3">
    <label for="u_password" class="form-label">Password</label>
    <input type="password" v-model="user.u_password" class="form-control" id="u_password" placeholder="Give a Strong Password" required>
  </div>

  <div class="d-flex justify-content-center mt-3">
            <button type="submit" class="btn btn-primary">Login</button>
        </div>
  </form>
</div>
</template>

<script>
import navbar from './navbar.vue';
export default {
    name:"user_signup",
    components:{navbar},
    data(){
      return { 
        user:{
          u_password:'',
          u_mail:''}
      }
    },
    methods: {
      async signUp(){
        try {
          const response = await fetch(`http://127.0.0.1:5000/user/register`, {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify(this.user),
          });
  
          if (!response.ok) throw new Error(`Error: ${response.statusText}`);
  
          alert("Acoount has been Creater successfully!");
          this.$router.push(`/`)
        } catch (error) {
          console.error("Failed to Create Account", error);
          alert("Failed to Create Account");
        }
      }
    }
}
</script>

<style>

</style>