<template>
  <AdminNavbar/>
  <hr> 
<h1 align="center">All Subjects</h1> <hr>
<div class="card text-center" v-for="(sub,index) in subjects" :key="index" >
<div class="card-header"></div>
<div class="card-body">
  <router-link :to="'/user/'+sub.sub_id+'/sub_chapters'"> <h1 class="card-title">{{ sub.sub_name }}</h1></router-link>
  <p class="card-text">Total no. of Chapters: {{ sub.chaps }}</p>
  
</div><hr>
</div>
  
</template>

<script>
import AdminNavbar from './navbar.vue'
export default {
  name:"user_home",
  components:{
    AdminNavbar
  },
  data(){
    return{subjects:[]};
  },
  mounted(){this.fetchsubjects();},

  methods:{
    async fetchsubjects(){
      try{
        const response=await fetch("http://127.0.0.1:5000/user/subjects");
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

</style>