<template>
    <AdminNavbar page="home" @search="filterSubjects" />
    <hr>
    <div class="card text-center" >
  <div class="card-header"></div>
  <div class="card-body">
    <a href="/admin/add_subject" class="btn btn-success">Add Subject</a>
  </div>
  </div>
  <hr>  
  <h1 align="center">All Subjects</h1> <hr>
  <div class="card text-center" v-for="(sub,index) in subjects" :key="index" >
  <div class="card-header"></div>
  <div class="card-body">
    <router-link :to="'/admin/'+sub.sub_id+'/sub_chapters'"> <h1 class="card-title">{{ sub.sub_name }}</h1></router-link>
    <p class="card-text">Total no. of Chapters: {{ sub.chaps }}</p>
    <router-link :to="'/admin/'+sub.sub_id+'/edit_subject'" class="btn btn-primary btn1">Edit Subject</router-link>
    <!-- <a href="/admin/edit_subject" class="btn btn-primary btn1">Edit Subject</a> <nbsp></nbsp><nbsp></nbsp> -->
    <button @click="deleteSubject(sub.sub_id)" class="btn btn-danger">Delete Subject</button>
  </div><hr>
  </div>
    
</template>

<script>
  import AdminNavbar from './navbar.vue'
  export default {
    name:"home",
    components:{
      AdminNavbar
    },
    data(){
      return{subjects:[], filterSubjects:[]};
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

      filterSubjects(query) {
      this.filteredSubjects = this.subjects.filter(sub =>
        sub.sub_name.toLowerCase().includes(query.toLowerCase())
      );
      
      },

    
      async deleteSubject(id) {
  if (!confirm("Are you sure you want to delete this subject?")) return;

  try {
    const response = await fetch(`http://127.0.0.1:5000/admin/${id}/delete_subject`, {
      method: "DELETE",
    });

    if (response.status !== 204) {
      throw new Error("Error deleting subject");
    }

    alert("Subject deleted successfully!");
    this.fetchsubjects(); // Refresh subject list
    
  } catch (error) {
    console.error("Failed to delete subject:", error);
  }
}
  },
  };
  </script>

<style>

</style>