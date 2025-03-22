<template>
  <Navbar/>
  <hr> 
  <h1 align="center">All Subjects</h1> <hr>
  <div class="card text-center" v-for="(sub,index) in subjects" :key="index" >
  <div class="card-header"></div>
  <div class="card-body">
  <router-link :to="'/user/'+this.u_id+'/'+sub.sub_id+'/sub_chapters'"> <h1 class="card-title">{{ sub.sub_name }}</h1></router-link>
  <p class="card-text">Total no. of Chapters: {{ sub.chaps }}</p>
  </div>
  <hr>
  </div>
  
</template>

<script>
import Navbar from './navbar.vue'
export default {
  name:"user_home",
  components:{
    Navbar
  },
  data(){
    return{subjects:[],
          u_id:this.$route.params.u_id
    };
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