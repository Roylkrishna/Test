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
  <h1 align="center">All Chapter of {{ sub.sub_name }}</h1><hr>
  <div class="card text-center" v-for="(chap,index) in chapters" :key="index" >
  <div class="card-header"></div>
  <div class="card-body">
    <h1 class="card-title">{{ chap.c_name }}</h1>
    <!-- <p class="card-text">Total no. of Quizzes: {{ sub.chaps }}</p> -->
    <router-link :to="'/admin/'+chap.c_id+'/edit_chap'" class="btn btn-primary btn1">Edit Chapter</router-link>
    <!-- <a href="/admin/edit_subject" class="btn btn-primary btn1">Edit Subject</a> <nbsp></nbsp><nbsp></nbsp> -->
    <button @click="deletechapter(chap.c_id)" class="btn btn-danger">Delete Chapter</button>
  </div><hr>
  </div>
    
</template>

<script>
  import AdminNavbar from './navbar.vue'
  export default {
    name:"sub_chapters",
    components:{
      AdminNavbar
    },
    data(){
      return{chapters:[]};
    },
    mounted(){this.fetchchapters();},

    methods:{
      async fetchchapters(){
        try{
          const response=await fetch(`http://127.0.0.1:5000/admin/${sub_id}/sub_chaps`);
          if (!response.ok){throw new error("Failed to fetch Chapters");}
          this.chapters=await response.json()
        } catch (error){
          console.error("Error in fetching Chapters", error)
        }
      },

    
async deletechapter(id) {
  if (!confirm("Are you sure you want to delete this chapter?")) return;

  try {
    const response = await fetch(`http://127.0.0.1:5000/admin/${id}/delete_chapter`, {
      method: "DELETE",
    });

    if (response.status !== 204) {
      throw new Error("Error deleting chapter");
    }

    alert("Chapter deleted successfully!");
    this.fetchchapters(); // Refresh subject list
    
  } catch (error) {
    console.error("Failed to delete Chapter:", error);
  }
}
  },
  };
  </script>

<style>

</style>