<template>
    <AdminNavbar />
    <h4>Add a Question </h4>
    <div>
      <h5>
        Quiz Name : {{ quiz.q_name }} | Chapter Name : {{ chapter.c_name }}
      </h5>
    </div>
    <div>
      <!-- <h6>Subject Name : {{ chapter.c_sub.s_name }}</h6> -->
    </div>
  
    <div class="form">
      <form @submit.prevent="addQuestion">
        <div class="mb-3">
          <label for="qu_stat" class="form-label">Question Statement</label>
          <textarea v-model="question.qu_stat" class="form-control" id="qu_stat" placeholder="Enter the Question Statement" required></textarea>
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
          <label for="op4" class="form-label">Right Option</label>
          <select name="r_op" id="r_op" v-model="question.r_op" class="form-control" required>
            <option v-for="i in [1,2,3,4]" :key="i" :value="i">{{ i }}</option>
          </select>
        </div>
  
  
        <div class="d-flex justify-content-center mt-3">
          <button type="submit" class="btn btn-success">Add Question</button>
        </div>
      </form>
    </div>
  </template>
  
  <script>
  import AdminNavbar from "./navbar.vue";
  
  export default {
    name: "add_Question",
    components: {
      AdminNavbar,
    },
    data() {
      return {
        question:{
            q_stat:'',
            op1:'',
            op2:'',
            op3:'',
            op4:'',
            r_op:''
        },
        chapter:{},
        quiz:{}
      };
    },
    mounted(){this.fetchChapter();},

    methods: {
      // fetchchapter
      async fetchChapter() {
        const q_id = this.$route.params.q_id;
        try {
          const quiz_response = await fetch(`http://127.0.0.1:5000/admin/${q_id}/quiz`);
          if (!quiz_response.ok) throw new Error("Failed to fetch quiz");
          this.quiz = await quiz_response.json();
          const chapter_response=await fetch(`http://127.0.0.1:5000/admin/${this.quiz.q_chap_id}/chapter`)
          if (!chapter_response.ok) throw new Error("Failed to fetch Chapter");
          this.chapter = await chapter_response.json();
        } catch (error) {
          console.error("Error fetching quiz or chapter:", error);
        }
      },

      // addQuestion
      async addQuestion(){
        const q_id=this.$route.params.q_id;
        try {
          const response = await fetch(`http://127.0.0.1:5000/admin/${q_id}/add_question`, {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify(this.question),
          });
  
          if (!response.ok) throw new Error(`Error: ${response.statusText}`);
  
          alert("Question added successfully!");
          this.$router.push(`/admin/${q_id}/view_quiz`)
        } catch (error) {
          console.error("Failed to add Question:", error);
          alert("Failed to add Question.");
        }
      },
    },
  };
  </script>
  
  <style>
  </style>
  