<template>
    <AdminNavbar/>
    <hr>
    <div class="card text-center" >
  <div class="card-header"></div>
  <div class="card-body">
    <a href="/admin/add_quiz" class="btn btn-success">Add Quiz</a>
  </div>
  </div>
  <hr>  
  <h1 align="center">All Quizzes</h1> <hr>
  <div class="card text-center" v-for="(quiz,index) in quizzes" :key="index" >
  <div class="card-header"></div>
  <div class="card-body">
    <h1 class="card-title">{{ quiz.q_name }}</h1>
    <p class="card-text">Total no. of Questions: {{ quiz.ques }}</p>
    <router-link :to="'/admin/'+quiz.q_id+'/quiz_subject'" class="btn btn-primary btn1">Edit Quiz</router-link>

    <a href="/admin/edit_subject" class="btn btn-primary btn1">Edit Subject</a> <nbsp></nbsp><nbsp></nbsp>
    <!-- <button @click="deleteQuiz(quiz.q_id)" class="btn btn-danger">Delete Quiz</button> -->
  </div><hr>
  </div>
    
</template>

<script>
  import AdminNavbar from './navbar.vue'
  export default {
    name:"quizzes",
    components:{
      AdminNavbar
    },
    data(){
      return{quizzes:[]};
    },
    mounted(){this.fetchquizzes();},

    methods:{
      async fetchquizzes(){
        try{
          const response=await fetch("http://127.0.0.1:5000/admin/all_quizzes");
          if (!response.ok){throw new error("Failed to fetch Quizzes");}
          this.quizzes=await response.json()
        } catch (error){
          console.error("Error in fetching Quizzes", error)
        }
      },

    
      async deleteQuiz(id) {
  if (!confirm("Are you sure you want to delete this Quiz?")) return;

  try {
    const response = await fetch(`http://127.0.0.1:5000/admin/${id}/delete_quiz`, {
      method: "DELETE",
    });

    if (response.status !== 204) {
      throw new Error("Error in deleting Quiz");
    }

    alert("Quiz deleted successfully!");
    this.fetchquizzes(); // Refresh subject list
    
  } catch (error) {
    console.error("Failed to delete Quiz:", error);
  }
}
  },
  };
  </script>

<style>

</style>