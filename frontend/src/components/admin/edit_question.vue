<template>
    <AdminNavbar />
    <h4>Edit Question </h4>
    <div>
      <h5>
        Quiz Name : {{ quiz.q_name }} 
      </h5>
    </div>
    <div>
      <!-- <h6>Subject Name : {{ chapter.c_sub.s_name }}</h6> -->
    </div>
  
    <div class="form">
      <form @submit.prevent="editQuestion">
        <div class="mb-3">
          <label for="qu_stat" class="form-label">Question Statement</label>
          <textarea v-model="question.stat" class="form-control" id="qu_stat" placeholder="Enter the Question Statement" required></textarea>
        </div>

        <div class="mb-3">
          <label for="op1" class="form-label">Option 1</label>
          <textarea v-model="question.op1" class="form-control" id="op1" placeholder="Enter the First Option" required></textarea>
        </div>
  
        <div class="mb-3">
          <label for="op2" class="form-label">Option 2</label>
          <textarea v-model="question.op2" class="form-control" id="op2" placeholder="Enter the Second Option" required></textarea>
        </div>
  
        <div class="mb-3">
          <label for="op3" class="form-label">Option 3</label>
          <textarea v-model="question.op3" class="form-control" id="op3" placeholder="Enter the Third Option" required></textarea>
        </div>
  
        <div class="mb-3">
          <label for="op4" class="form-label">Option 4</label>
          <textarea v-model="question.op4" class="form-control" id="op4" placeholder="Enter the Fourth Option" required></textarea>
        </div>
        <div class="mb-3">
          <label for="op4" class="form-label">Right Option {{ question.r_op }}</label>
          <select name="r_op" id="r_op" v-model="question.r_op" class="form-control" required>
            <option v-for="i in [1,2,3,4]" :key="i" :value="i">{{ i }}</option>
          </select>
        </div>
  
  
        <div class="d-flex justify-content-center mt-3">
          <button type="submit" class="btn btn-success">Edit Question</button>
        </div>
      </form>
    </div>
  </template>
  
  <script>
  import AdminNavbar from "./navbar.vue";
  
  export default {
    name: "edit_question",
    components: {
      AdminNavbar,
    },
    data() {
      return {
        question:{
            stat:'',
            op1:'',
            op2:'',
            op3:'',
            op4:'',
            r_op:''
        },
        quiz:{}
      };
    },
    mounted(){this.fetchQuiz(); this.fetchQuestion();},

    methods: {
        // Fetch Question
        async fetchQuestion() {
        const qu_id = this.$route.params.question_id;
        try {
          const response = await fetch(`http://127.0.0.1:5000/admin/${qu_id}/question`);
          if (!response.ok) throw new Error("Failed to fetch Question");
          this.question = await response.json();
        } catch (error) {
          console.error("Error in fetching Question", error);
        }
      },

      // fetchcquiz
      async fetchQuiz() {
        const q_id = this.$route.params.quiz_id;
        try {
          const quiz_response = await fetch(`http://127.0.0.1:5000/admin/${q_id}/quiz`);
          if (!quiz_response.ok) throw new Error("Failed to fetch quiz");
          this.quiz = await quiz_response.json();
        } catch (error) {
          console.error("Error fetching quiz", error);
        }
      },

      // addQuestion
      async editQuestion(){
        const q_id=this.$route.params.question_id;
        try {
          const response = await fetch(`http://127.0.0.1:5000/admin/${q_id}/edit_question`, {
            method: "PUT",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify(this.question),
          });
  
          if (!response.ok) throw new Error(`Error: ${response.statusText}`);
  
          alert("Question Edited successfully!");
          this.$router.push(`/admin/${this.quiz.q_id}/view_quiz`)
        } catch (error) {
          console.error("Failed to Edit Question:", error);
          alert("Failed to Edit Question.");
        }
      },
    },
  };
  </script>
  
  <style>
  </style>
  