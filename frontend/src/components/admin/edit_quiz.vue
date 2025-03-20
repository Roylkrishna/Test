<template>
  <AdminNavbar />
  <h1>Edit Quiz</h1>

  <div class="form">
    <form @submit.prevent="editQuiz">
      <div class="mb3">
        <label for="q_name" class="form-label" >Quiz Name</label>
        <input type="text" v-model="quiz.q_name" class="form-control" id="q_name" required>
      </div>
      <div class="mb-3">
        <label for="q_date" class="form-label">Quiz Date</label>
        <input type="date" v-model="quiz.q_date" class="form-control" id="q_date" required/>
      </div>

      <div class="mb-3">
        <label for="q_time" class="form-label">Quiz Duration (Minutes)</label>
        <input type="number" v-model="quiz.q_time" class="form-control" id="q_time" placeholder="Enter duration in minutes" required />
      </div>
      <div class="mb-3">
        <label for="q_chap_id" class="form-label">Select Chapter</label>
        <select v-model="selected_chapter" class="form-control" id="q_chap_id" required>
          <option disabled value="">{{old_chapter.c_name}} </option>
          <option v-for="chapter in chapters" :key="chapter.c_id" :value="chapter"> {{ chapter.c_name }} | ( {{ chapter.c_sub.s_name }} ) </option>
        </select>
      </div>

      <div class="mb-3">
        <label for="q_level" class="form-label">Difficulty Level</label>
        <select v-model="quiz.q_level" class="form-control" id="q_level" required>
          <option value="Easy">Easy</option>
          <option value="Medium">Medium</option>
          <option value="Hard">Hard</option>
        </select>
      </div>

      <div class="d-flex justify-content-center mt-3">
        <button type="submit" class="btn btn-success">Edit Quiz</button>
      </div>
    </form>
  </div>
</template>

<script>
import AdminNavbar from "./navbar.vue";

export default {
  name: "edit_quiz",
  components: {
    AdminNavbar,
  },
  data() {
    return {
      quiz: {
        q_id:'',
        q_name:'',
        q_date: '',
        q_time: '',
        q_chap_id: '',
        q_sub_id:'',
        q_level: '',
      },
      chapters: [],
      selected_chapter:'',
      old_chapter:''
    };
  },
  mounted() {
    this.fetchQuiz().then(()=>{this.fetchChapter(this.quiz.q_chap_id)});
    this.fetchChapters();
  },
  methods: {
    // fetchchapter
    async fetchChapters() {
      try {
        const response = await fetch("http://127.0.0.1:5000/admin/all_chaps");
        if (!response.ok) throw new Error("Failed to fetch chapters");
        this.chapters = await response.json();
      } catch (error) {
        console.error("Error fetching chapters:", error);
      }
    },
    
    // fetchQuiz
    async fetchQuiz(){
      const q_id=this.$route.params.id;
      try{
      const response = await fetch(`http://127.0.0.1:5000/admin/${q_id}/quiz`);
      if (!response.ok) throw new Error("Failed to fetch Quiz data");
      this.quiz=await response.json();
      } catch(error){
        console.error("Error in Getching Quiz Data", error);
      }
    },
    async fetchChapter(c_id){
      const response = await fetch(`http://127.0.0.1:5000/admin/${c_id}/chapter`);
      this.old_chapter = await response.json();
    },

    // editQuiz
    async editQuiz() {
      console.log(this.old_chapter.c_id);
      console.log(this.selected_chapter.c_id);

      const q = {
        q_name:this.quiz.q_name,
        q_time: this.quiz.q_time,
        q_level: this.quiz.q_level,
        q_chap_id:this.selected_chapter.c_id,
        q_sub_id:this.selected_chapter.c_sub.s_id
      };

      try {
        const response = await fetch(`http://127.0.0.1:5000/admin/${this.quiz.q_id}/edit_quiz`,
          {
            method: "PUT",
            headers: {"Content-Type": "application/json",},
            body: JSON.stringify(q),
      });

        if (!response.ok) throw new Error(`Error: ${response.statusText}`);

        alert("Quiz Edited successfully!");
        this.$router.push(`/admin/${this.selected_chapter.c_id}/chap_quizzes`);
      } catch (error) {
        console.error("Failed to Edit quiz:", error);
        alert("Failed to Edit quiz.");
      }
    },
  },
};
</script>

<style>
/* Add your styles here */
</style>
