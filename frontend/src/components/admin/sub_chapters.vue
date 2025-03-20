<template>
    <AdminNavbar/>
    <hr>
    <div class="card text-center" >
  <div class="card-header"></div>
  <div class="card-body">
    <a href="/admin/add_chapter" class="btn btn-success">Add Chapter</a>
  </div>
  </div>
  <hr>  
  <h1 align="center">All Chapter of {{ subject.s_name }}</h1><hr>
  <div class="card text-center" v-for="(chap,index) in chapters" :key="index" >
  <div class="card-header"></div>
  <div class="card-body">
    <router-link :to="'/admin/'+chap.c_id+'/chap_quizzes'"><h1 class="card-title">{{ chap.c_name }}</h1></router-link>
    <h5><b>Description :</b> {{ chap.c_desc }}</h5>
    <p class="card-text">Total no. of Quizzes: {{ chap.c_qs }}</p>
    <router-link :to="'/admin/'+chap.c_id+'/edit_chapter'" class="btn btn-primary btn1">Edit Chapter</router-link>
    <button @click="deletechapter(chap.c_id)" class="btn btn-danger">Delete Chapter</button>
  </div><hr>
  </div>
    
</template>

<script>
  import router from '@/router/main_routes';
import AdminNavbar from './navbar.vue'
  export default {
    name:"sub_chapters",
    components:{
      AdminNavbar
    },
    data(){
      return{chapters:[],subject:{}};
    },
    mounted(){this.fetchchapters(),this.fetchsubject();},

    methods:{
      async fetchchapters(){
        const sub_id = this.$route.params.sub_id;
        try{
          const response=await fetch(`http://127.0.0.1:5000/admin/${sub_id}/sub_chaps`);
          if (!response.ok){throw new error("Failed to fetch Chapters");}
          this.chapters=await response.json()
        } catch (error){
          console.error("Error in fetching Chapters", error);
        }
      },
      async fetchsubject(){
        const sub_id = this.$route.params.sub_id;
        try{
            const response=await fetch(`http://127.0.0.1:5000/admin/${sub_id}/subject`);
            if (!response.ok){throw new error("Failed to fetch Subject");}
            this.subject=await response.json()
        }catch (error){
            console.error("error in fetching subject", error);
        }
      },

    
async deletechapter(id) {
  if (!confirm("Are you sure you want to delete this chapter?")) return;

  try {
    const response = await fetch(`http://127.0.0.1:5000/admin/${id}/delete_chapter`, {
      method: "DELETE",
    });

    if (!response.ok) {
      throw new Error("Error deleting chapter");
    } alert("Chapter deleted successfully!");
    this.fetchchapters();
    // this.$router.push(`/admin/${this.chapter.c_sub_id}/sub_chapters`);
    
  } catch (error) {
    console.error("Failed to delete Chapter:", error);
  }
}
  },
  };
  </script>

<style>

</style>