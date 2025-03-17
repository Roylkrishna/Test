<template>
    <AdminNavbar />
  <div class="card text-center" >
  <div class="card-header"> </div>
  <div class="card-body">
    <h1 class="card-title">{{ quiz.q_name }}</h1>
    <p class="card-text">Chapter: <b>{{ chapter.c_name }}</b> | Subject : <b> {{ this.subject.s_name }}</b></p>
    <p class="card-text">Time : <b>{{ quiz.q_time }} min</b> | Created on <b>{{ quiz.q_date }}</b>  Total no. of Questions: {{ quiz.questions }} </p>
    <h4>Level : {{ quiz.q_level }}</h4>
    <div :style="{marginBottom:'30px'}">
    <router-link :to="'/admin/'+q_id+'/edit_quiz'"><button class="btn btn-info">Edit About Quiz </button></router-link>
    <button @click="deleteQuiz(q_id)" class="btn btn-danger" >Delete Quiz</button>
    </div>
  </div><hr>
  </div>
  <h1 v-if="questions.length==0">No Question</h1>
  <h1 v-else v-for="q in questions" :key="q.qu_id">{{ q.qu_stat }}</h1>
  <div class="card text-center" >
  <div class="card-header"> </div>
  <div class="card-body">
    <router-link :to="'/admin/'+q_id+'/add_question'"><button class="btn btn-success">Add Question </button></router-link>
    </div>
  </div>
    
  </template>
  
  <script>
  import AdminNavbar from "./navbar.vue";
  
  export default {
    name: "view_quiz",
    components: {
      AdminNavbar,
    },
    data() {
      return {
        quiz: {
          q_name:"",
          q_date: "",
          q_time: "",
          q_chap_id: "",
          q_sub_id:"",
          q_level: "",
        },
        q_id:this.$route.params.q_id,
        subject:{},
        chapter:{},
        questions:[]
      };
    },
    mounted() {
      this.fetchQuiz().then(()=>{this.fetchChapter(this.quiz.q_chap_id)});
      this.fetchsubject(this.quiz.q_sub_id);
    },
    methods: {
      // Fetch subject
      async fetchsubject(s_id){
      const response= await fetch(`http://127.0.0.1:5000/admin/${s_id}/subject`);
      const subject=await response.json();
      this.subject=subject;
   },
      
      // fetchQuiz
      async fetchQuiz(){
        const q_id=this.$route.params.q_id;
        try{
        const response = await fetch(`http://127.0.0.1:5000/admin/${q_id}/quiz`);
        if (!response.ok) throw new Error("Failed to fetch Quiz data");
        this.quiz=await response.json();
        } catch(error){
          console.error("Error in Getching Quiz Data", error);
        }
      },
      // fetchquestions
      async fetchQuestions(){
        const q_id=this.$route.params.q_id;
        try{
        const response = await fetch(`http://127.0.0.1:5000/admin/${q_id}/quiz_questions`);
        if (!response.ok) throw new Error("Failed to fetch Question data");
        this.questions=await response.json();
        console.log(questions)
        } catch(error){
          console.error("Error in Getching Questions", error);
        }
      },


      // fetchchapter
      async fetchChapter(c_id){
        const response = await fetch(`http://127.0.0.1:5000/admin/${c_id}/chapter`);
        this.selected_chapter = await response.json();
      },
    },
  };
  </script>
  
  <style>
  /* Add your styles here */
  </style>
  