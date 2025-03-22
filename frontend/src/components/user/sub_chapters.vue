<template>
    <AdminNavbar/>
  <hr>  
  <h1 align="center">All Chapter of {{ subject.s_name }}</h1><hr>
  <div class="card text-center" v-for="(chap,index) in chapters" :key="index" >
  <div class="card-header"></div>
  <div class="card-body">
    <router-link :to="'/user/'+this.u_id+'/'+chap.c_id+'/user_chap_quizzes'"><h1 class="card-title">{{ chap.c_name }}</h1></router-link>
    <h5><b>Description :</b> {{ chap.c_desc }}</h5>
    <p class="card-text">Total no. of Quizzes: {{ chap.c_qs }}</p>
  </div><hr>
  </div>
    
</template>

<script>
  import router from '@/router/main_routes';
import AdminNavbar from './navbar.vue'
  export default {
    name:"user_sub_chapters",
    components:{
      AdminNavbar
    },
    data(){
      return{chapters:[],subject:{},u_id:this.$route.params.u_id};
    },
    mounted(){this.fetchchapters(),this.fetchsubject();},

    methods:{
      async fetchchapters(){
        const sub_id = this.$route.params.sub_id;
        try{
          const response=await fetch(`http://127.0.0.1:5000/user/${sub_id}/sub_chaps`);
          if (!response.ok){throw new error("Failed to fetch Chapters");}
          this.chapters=await response.json()
        } catch (error){
          console.error("Error in fetching Chapters", error);
        }
      },
      async fetchsubject(){
        const sub_id = this.$route.params.sub_id;
        try{
            const response=await fetch(`http://127.0.0.1:5000/user/${sub_id}/subject`);
            if (!response.ok){throw new error("Failed to fetch Subject");}
            this.subject=await response.json()
        }catch (error){
            console.error("error in fetching subject", error);
        }
      },
  },
  };
  </script>

<style>

</style>