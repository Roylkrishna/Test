<template>
  <hr>  
  <h1 align="center">All Attempted Quizzes</h1> <hr>
  <div class="card text-center" v-for="(quiz,index) in quizzes" :key="index" >
  <div class="card-header"></div>
  <div class="card-body">
    <router-link :to="'/user/'+quiz.q_id+'/view_quiz'"><h1 class="card-title">{{ quiz.q_name }}</h1></router-link>
    <p class="card-text">Time : <b>{{ quiz.q_time }} min</b>  Total no. of Questions: {{ quiz.questions }} </p>
    <h4>Level : {{ quiz.q_level }} | Your Score : {{ quiz.score }}</h4>
  </div><hr>
  </div>
    
</template>

<script>
  import AdminNavbar from './navbar.vue'
  export default {
    name:"user_quizzes",
    components:{

    },
    data(){
      return{
        u_id:this.$route.params.u_id,
        quizzes:[],
        subject:{},
        chapter:{},
      };
    },
    mounted(){ this.fetchquizzes().then(()=> {this.fetchsubject(this.quizzes[0].q_sub_id)})},

    methods:{
      async fetchquizzes(){
        try{
          const response=await fetch(`http://127.0.0.1:5000/user/${this.u_id}/attempted_quizzes`);
          if (!response.ok){throw new Error("Failed to fetch Quizzes");}
          this.quizzes=await response.json()
        } catch (error){
          console.error("Error in fetching Quizzes", error)
        }
      },
  },
  };
  </script>

<style>

</style>