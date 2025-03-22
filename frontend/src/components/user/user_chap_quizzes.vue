<template>
  <hr>  
  <h1 align="center">All Quizzes of {{ this.chapter.c_name }}</h1> <hr>
  <div class="card text-center" v-for="(quiz,index) in quizzes" :key="index">
  <div class="card-header"></div>
  <div class="card-body">
    <router-link :to="'/user/'+this.u_id+'/'+quiz.q_id+'/user_view_quiz'"><h1 class="card-title">{{ quiz.q_name }}</h1></router-link>
    <p class="card-text">Chapter: <b>{{ quiz.q_chapter.c_name }}</b> | Subject : <b> {{ this.subject.s_name }}</b></p>
    <p class="card-text">Time : <b>{{ quiz.q_time }} min</b> | Created on <b>{{ quiz.q_date }}</b>  Total no. of Questions: {{ quiz.questions }} </p>
    <h4>Level : {{ quiz.q_level }}</h4>
    <div v-if="!attempted_quizzes.includes(quiz.q_id)">
    <router-link :to="'/user/'+this.u_id+'/'+quiz.q_id+'/user_view_quiz'"><button class="btn btn-dark">Start Quiz</button></router-link>
    </div>
    <h4 v-else><button class="btn btn-success">Attempted</button></h4>
    </div><hr>
  </div>
    
</template>

<script>
  import AdminNavbar from './navbar.vue'
  export default {
    name:"user_chap_quizzes",
    components:{

    },
    data(){
      return{
        u_id:this.$route.params.u_id,
        quizzes:[],
        subject:{},
        chapter:{},
        attempted_quizzes:[]
      };
    },
    mounted(){ this.fetchquizzes().then(()=> {this.fetchsubject(this.quizzes[0].q_sub_id)})
    this.fetchAttemptedQuizzes()
    },

    methods:{
      async fetchquizzes(){
        const c_id = this.$route.params.c_id;
        try{
          const response=await fetch(`http://127.0.0.1:5000/user/${c_id}/chap_quizzes`);
          const chap=await fetch(`http://127.0.0.1:5000/user/${c_id}/chapter`);
          this.chapter = await chap.json();
          if (!response.ok){throw new Error("Failed to fetch Quizzes");}
          this.quizzes=await response.json()
        } catch (error){
          console.error("Error in fetching Quizzes", error)
        }
      },

      async fetchsubject(s_id){
        const response= await fetch(`http://127.0.0.1:5000/user/${s_id}/subject`);
        const subject=await response.json();
        this.subject=subject;
      },

      async fetchAttemptedQuizzes(){
        const response= await fetch(`http://127.0.0.1:5000/user/${this.u_id}/responses`);
        const data=await response.json();
        this.attempted_quizzes=data;
      }

  },
  };
  </script>

<style>

</style>