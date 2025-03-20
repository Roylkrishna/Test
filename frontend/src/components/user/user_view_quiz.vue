<template>
  <div class="card text-center" >
  <div class="card-header"> </div>
  <div class="card-body">
    <h1 class="card-title">{{ quiz.q_name }}</h1>
    <p class="card-text">Chapter: <b>{{ chapter.c_name }}</b> | Subject : <b> {{ subject.s_name }}</b></p>
    <p class="card-text">Time : <b>{{ quiz.q_time }} min</b> | Created on <b>{{ quiz.q_date }}</b>  Total no. of Questions: {{ quiz.questions }} </p>
    <h4>Level : {{ quiz.q_level }}</h4>
  </div><hr>
  </div>

<h1 v-if="questions.length == 0">No Questions Available</h1>
<form v-else @submit.prevent="submitQuiz">
  <div class="card text-center" v-for="ques in questions" :key="ques.qu_id">
    <div class="card-body">
      <h4 align="left" class="container">Q: {{ ques.stat }}</h4>
      <div v-for="i in [1, 2, 3, 4]" :key="i" class="container">
        <input :id="'option_' + ques.qu_id + '_' + i" class="container" type="radio" :name="'question_' + ques.qu_id"  :value="ques['op'+i]" 
        v-model="user_response.response[ques.qu_id]">
        <label :for="'option_' + ques.qu_id + '_' + i" class="form-check-label">{{ i }}: {{ ques['op' + i] }}</label>
      </div>
    </div>
    <hr />
  </div>

  <div class="d-flex justify-content-center mt-3">
    <button type="submit" class="btn btn-success">Submit Quiz</button>
  </div>
</form>

    
  </template>
  
  <script>
  import AdminNavbar from "./navbar.vue";
  
  export default {
    name: "user_view_quiz",
    components: {
      AdminNavbar,
    },
    data() {
  return {
    quiz: {},
    q_id: this.$route.params.q_id,
    subject: {},
    chapter: {},
    questions: [],
    user_response: {
      u_id: '',
      response: {} // Ensure this is an empty object, not undefined
    }
  };
}
,
    mounted() {
      this.fetchQuiz().then(()=>{this.fetchChapter(this.quiz.q_chap_id)}).then(()=>{this.fetchsubject(this.quiz.q_sub_id)}) ;
      this.fetchQuestions();
    },
    methods: {
      // Fetch subject
      async fetchsubject(s_id){
      const response= await fetch(`http://127.0.0.1:5000/user/${s_id}/subject`);
      const subject=await response.json();
      this.subject=subject;
   },
      
      // fetchQuiz
      async fetchQuiz(){
        const q_id=this.$route.params.q_id;
        try{
        const response = await fetch(`http://127.0.0.1:5000/user/${q_id}/quiz`);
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
        const response = await fetch(`http://127.0.0.1:5000/user/${q_id}/quiz_questions`);
        if (!response.ok) throw new Error("Failed to fetch Question data");
        this.questions=await response.json();
        console.log(questions)
        } catch(error){
          console.error("Error in Getching Questions", error);
        }
      },
      // fetchchapter
      async fetchChapter(c_id){
        const response = await fetch(`http://127.0.0.1:5000/user/${c_id}/chapter`);
        this.chapter = await response.json();
      },
    },
  };
  </script>
  
  <style>
  </style>
  