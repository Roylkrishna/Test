<template>
  <Navbar/>
  <div class="card text-center" >
  <div class="card-header"> </div>
  <div class="card-body">
    <h1 class="card-title">{{ quiz.q_name }}</h1> 
    <p class="card-text">Chapter: <b>{{ chapter.c_name }}</b> | Subject : <b> {{ subject.s_name }}</b></p>
    <p class="card-text">Time : <b>{{ quiz.q_time }} min</b> | Created on <b>{{ quiz.q_date }}</b>  Total no. of Questions: {{ quiz.questions }} </p>
    <h4>Level : {{ quiz.q_level }} </h4>
    <button style="float: right;" class="btn btn-danger">
    Time Left : {{ Math.floor(timeLeft / 60) }}:{{ (timeLeft % 60).toString().padStart(2, '0') }} min
    </button>

  </div><hr>
  </div>

<h1 v-if="questions.length == 0">No Questions Available</h1>
<form v-else @submit.prevent="submitResponse">
  <div class="card text-center" v-for="ques in questions" :key="ques.question_id">
    <div class="card-body">
      <h4 align="left" class="container">Q: {{ ques.stat }}</h4>
      <div>
          <p></p>
        </div>
      <div v-for="i in [1, 2, 3, 4]" :key="i" align="left" class="container">
        
        <input :id="'option_' + ques.question_id + '_' + i" class="" type="radio" :name="'question_' + ques.question_id"  :value="i" 
        v-model="response[ques.question_id]">
        <label :for="'option_' + ques.question_id + '_' + i" class="" ><h5>{{ i }}: {{ ques['op' + i] }}</h5></label>
        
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
  import Navbar from "./navbar.vue";
  
  export default {
    name: "user_view_quiz",
    components: {
      Navbar,
    },
    data() {
  return {
    quiz: {},
    q_id: this.$route.params.q_id,
    u_id:this.$route.params.u_id,
    subject: {},
    chapter: {},
    questions: [],
    response: {},
    timeLeft:0,
    timerInterval:null
  };
}
,
    mounted() {
      this.fetchQuiz().then(()=>{this.fetchChapter(this.quiz.q_chap_id)}).then(()=>{this.fetchsubject(this.quiz.q_sub_id)}) ;
      this.fetchQuestions().then(()=>{this.responsePopulate(this.questions)}); this.startTimer()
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
        this.timeLeft = this.quiz.q_time * 60;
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

        } catch(error){
          console.error("Error in Getching Questions", error);
        }
      },
      // fetchchapter
      async fetchChapter(c_id){
        const response = await fetch(`http://127.0.0.1:5000/user/${c_id}/chapter`);
        this.chapter = await response.json();
      },

      async responsePopulate(questions) {
        for (let ques of questions) {
          this.response[String(ques.question_id)] = null; 
        }
      },
      //Timer
      startTimer() {
        if (this.timerInterval) return; // Prevent multiple timers
        this.timerInterval = setInterval(() => {
        if (this.timeLeft > 0) {
          this.timeLeft--;
          } else {
          this.stopTimer();
          alert("Time's up! Submitting your quiz...");
          this.submitResponse();
        }
        }, 1000);
        },

      stopTimer() {
        clearInterval(this.timerInterval);
        this.timerInterval = null;
        },

      // submitResponse
      async submitResponse() {
        this.stopTimer();
        try {
          const response = await fetch(`http://127.0.0.1:5000/user/${this.u_id}/${this.q_id}/quiz_submit`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(this.response),
            }
          );
    if (!response.ok) throw new Error("Submission failed");
    const data = await response.json();
    alert("Your Score is "+data.score);
  } catch (error) {
    console.error("Error submitting quiz", error);
    alert("Failed to submit quiz.");
  }
}

    },
  };
  </script>
  
  <style>
  </style>
  