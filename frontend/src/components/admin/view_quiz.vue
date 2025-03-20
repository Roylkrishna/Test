<template>
    <AdminNavbar />
  <div class="card text-center" >
  <div class="card-header"> </div>
  <div class="card-body">
    <h1 class="card-title">{{ quiz.q_name }}</h1>
    <p class="card-text">Chapter: <b>{{ chapter.c_name }}</b> | Subject : <b> {{ subject.s_name }}</b></p>
    <p class="card-text">Time : <b>{{ quiz.q_time }} min</b> | Created on <b>{{ quiz.q_date }}</b>  Total no. of Questions: {{ quiz.questions }} </p>
    <h4>Level : {{ quiz.q_level }}</h4>
    <router-link :to="'/admin/'+q_id+'/edit_quiz'"><button class="btn btn-info">Edit About Quiz </button></router-link>
    <button @click="deleteQuiz(q_id)" class="btn btn-danger" >Delete Quiz</button>
  </div><hr>
  </div>

  <h1 v-if="questions.length==0">No Question</h1>
  <div v-else class="card text-center" v-for="ques in questions" :key="ques.qu_id" >
  <div class="card-body">
    <h4 align="left" class="container">Q : {{ ques.stat}}</h4>
    <h5 align="left" class="container">1 : {{ ques.op1}}</h5>
    <h5 align="left" class="container">2 : {{ ques.op2}}</h5>
    <h5 align="left" class="container">3 : {{ ques.op3}}</h5>
    <h5 align="left" class="container">4 : {{ ques.op4}}</h5>
    <h5 align="left" class="container">Right Option : {{ ques[`op${ques.r_op}`] }}</h5>
    
    <router-link :to="'/admin/'+q_id+'/'+ques.question_id+'/edit_question'"><button class="btn btn-info">Edit Question</button></router-link>
    <button @click="deleteQuestion(ques.question_id)" class="btn btn-danger" >Delete Quistion</button>
  </div><hr>
  </div>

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
      this.fetchQuiz().then(()=>{this.fetchChapter(this.quiz.q_chap_id)}).then(()=>{this.fetchsubject(this.quiz.q_sub_id)}) ;
      this.fetchQuestions();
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
      async deleteQuestion(question_id){
        if(!confirm("Are you sure to delete Question?")) return;
        try{
          const response=await fetch(`http://127.0.0.1:5000/admin/${question_id}/delete_question`,{
            method:"DELETE"
          });
          if (response.status !==204){
            throw new Error("Error in deleting Question")
          }
          alert("Question deleted successfully");
          this.$router.push(`/admin/${this.q_id}/view_quiz`);
        }
        catch (error){
          console.error("Failed to delete Question", error)
        }

      },


      // fetchchapter
      async fetchChapter(c_id){
        const response = await fetch(`http://127.0.0.1:5000/admin/${c_id}/chapter`);
        this.chapter = await response.json();
      },
    },
  };
  </script>
  
  <style>
  /* Add your styles here */
  </style>
  