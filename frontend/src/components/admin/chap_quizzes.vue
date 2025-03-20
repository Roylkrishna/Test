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
  <h1 align="center">All Quizzes of {{ this.chapter.c_name }}</h1> <hr>
  <div class="card text-center" v-for="(quiz,index) in quizzes" :key="index" >
  <div class="card-header"></div>
  <div class="card-body">
    <router-link :to="'/admin/'+quiz.q_id+'/view_quiz'"><h1 class="card-title">{{ quiz.q_name }}</h1></router-link>
    <p class="card-text">Chapter: <b>{{ quiz.q_chapter.c_name }}</b> | Subject : <b> {{ this.subject.s_name }}</b></p>
    <p class="card-text">Time : <b>{{ quiz.q_time }} min</b> | Created on <b>{{ quiz.q_date }}</b>  Total no. of Questions: {{ quiz.questions }} </p>
    <h4>Level : {{ quiz.q_level }}</h4>
    <div :style="{marginBottom:'30px'}">
    <router-link :to="'/admin/'+quiz.q_id+'/edit_quiz'"><button class="btn btn-info">Edit About Quiz </button></router-link>
    <router-link :to="'/admin/'+quiz.q_id+'/view_quiz'"><button class="btn btn-dark">Edit Quiz</button></router-link>
    <button @click="deleteQuiz(quiz.q_id)" class="btn btn-danger" >Delete Quiz</button>
    </div>
  </div><hr>
  </div>
    
</template>

<script>
  import AdminNavbar from './navbar.vue'
  export default {
    name:"chap_quizzes",
    components:{
      AdminNavbar
    },
    data(){
      return{
        quizzes:[],
        subject:{},
        chapter:{}
      };
    },
    mounted(){ this.fetchquizzes().then(()=> {this.fetchsubject(this.quizzes[0].q_sub_id)})},

    methods:{
      async fetchquizzes(){
        const c_id = this.$route.params.c_id;
        try{
          const response=await fetch(`http://127.0.0.1:5000/admin/${c_id}/chap_quizzes`);
          const chap=await fetch(`http://127.0.0.1:5000/admin/${c_id}/chapter`);
          this.chapter = await chap.json();
          if (!response.ok){throw new Error("Failed to fetch Quizzes");}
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
    this.fetchquizzes();
    } catch (error) {
    console.error("Failed to delete Quiz:", error);
    }
   },
   async fetchsubject(s_id){
      const response= await fetch(`http://127.0.0.1:5000/admin/${s_id}/subject`);
      const subject=await response.json();
      this.subject=subject;
   }
  },
  };
  </script>

<style>

</style>