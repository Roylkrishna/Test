<template>
    <AdminNavbar />
    <h1>Add a Chapter</h1>
  
    <div class="form">
      <form @submit.prevent="addChapter">
        <div class="mb-3">
          <label for="c_name" class="form-label">Chapter Name</label>
          <input type="text" v-model="chapter.c_name" class="form-control" id="c_name" placeholder="Enter Chapter Name" required />
        </div>
  
        <div class="mb-3">
          <label for="c_desc" class="form-label">Chapter Description</label>
          <textarea v-model="chapter.c_desc" class="form-control" id="c_desc" placeholder="Enter Chapter Description" required></textarea>
        </div>
  
        <div class="mb-3">
          <label for="c_sub_id" class="form-label">Select Subject</label>
          <select v-model="chapter.c_sub_id" class="form-control" id="c_sub_id" required>
            <option v-for="subject in subjects" :key="subject.sub_id" :value="subject.sub_id">
              {{ subject.sub_name }}
            </option>
          </select>
        </div>
  
        <div class="d-flex justify-content-center mt-3">
          <button type="submit" class="btn btn-success">Add Chapter</button>
        </div>
      </form>
    </div>
  </template>
  
  <script>
  import AdminNavbar from "./navbar.vue";
  
  export default {
    name: "add_chapter",
    components: {
      AdminNavbar,
    },
    data() {
      return {
        chapter: {
          c_name: "",
          c_desc: "",
          c_sub_id: "",
        },
        subjects: [],
      };
    },
    mounted() {
      this.fetchSubjects();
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
      async addChapter() {
        if (!this.chapter.c_sub_id) {
          alert("Please select a subject!");
          return;
        }
  
        try {
          const response = await fetch(`http://127.0.0.1:5000/admin/${this.chapter.c_sub_id}/add_chapter`, {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify(this.chapter),
          });
  
          if (!response.ok) throw new Error(`Error: ${response.statusText}`);
  
          alert("Chapter added successfully!");
          this.chapter = { c_name: "", c_desc: "", c_sub_id: "" }; // Reset form
        } catch (error) {
          console.error("Failed to add chapter:", error);
          alert("Failed to add chapter.");
        }
      },
    },
  };
  </script>
  
  <style>
  /* Add your styles here */
  </style>
  