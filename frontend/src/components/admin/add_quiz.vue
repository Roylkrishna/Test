<template>
  <AdminNavbar />
  <h1>Create a Quiz</h1>

  <div class="form">
    <form @submit.prevent="createQuiz">
      <div class="mb-3">
        <label for="q_date" class="form-label">Quiz Date</label>
        <input type="date" v-model="quiz.q_date" class="form-control" id="q_date" required />
      </div>

      <div class="mb-3">
        <label for="q_time" class="form-label">Quiz Duration (Minutes)</label>
        <input type="number" v-model="quiz.q_time" class="form-control" id="q_time" placeholder="Enter duration in minutes" required />
      </div>

      <!-- <div class="mb-3">
        <label for="q_sub_id" class="form-label">Select Subject</label>
        <select v-model="quiz.q_sub_id" class="form-control" id="q_sub_id" required>
          <option v-for="subject in subjects" :key="subject.sub_id" :value="subject.sub_id">
            {{ subject.sub_name }}
          </option>
        </select>
      </div> -->

      <div class="mb-3">
        <label for="q_chap_id" class="form-label">Select Chapter</label>
        <select v-model="quiz.q_chap_id" class="form-control" id="q_chap_id" required>
          <option v-for="chapter in chapters" :key="chapter.c_id" :value="chapter.c_id">
            {{ chapter.c_name }} |  ( {{ chapter.c_sub.s_name }} )
          </option>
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
        <button type="submit" class="btn btn-success">Create Quiz</button>
      </div>
    </form>
  </div>
</template>

<script>
import AdminNavbar from "./navbar.vue";

export default {
  name: "add_quiz",
  components: {
    AdminNavbar,
  },
  data() {
    return {
      quiz: {
        q_date: "",
        q_time: "",
        q_sub_id: "",
        q_chap_id: "",
        q_level: "",
      },
      subjects: [],
      chapters: [],
    };
  },
  mounted() {
    this.fetchSubjects();
    this.fetchChapters();
  },
  methods: {
    async fetchSubjects() {
      try {
        const response = await fetch("http://127.0.0.1:5000/admin/subjects");
        if (!response.ok) throw new Error("Failed to fetch subjects");
        this.subjects = await response.json();
      } catch (error) {
        console.error("Error fetching subjects:", error);
      }
    },
    async fetchChapters() {
      try {
        const response = await fetch("http://127.0.0.1:5000/admin/all_chaps");
        if (!response.ok) throw new Error("Failed to fetch chapters");
        this.chapters = await response.json();
      } catch (error) {
        console.error("Error fetching chapters:", error);
      }
    },
    async createQuiz() {
      try {
        const response = await fetch(`http://127.0.0.1:5000/admin/${this.quiz.q_chap_id}/add_quiz`, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(this.quiz),
        });

        if (!response.ok) throw new Error(`Error: ${response.statusText}`);

        alert("Quiz created successfully!");
        this.quiz = { q_date: "", q_time: "", q_sub_id: "", q_chap_id: "", q_level: "" }; // Reset form
      } catch (error) {
        console.error("Failed to create quiz:", error);
        alert("Failed to create quiz.");
      }
    },
  },
};
</script>

<style>
/* Add your styles here */
</style>
