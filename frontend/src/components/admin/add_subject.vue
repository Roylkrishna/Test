<template>
    <AdminNavbar/>
    <div class="form">
      <form @submit.prevent="addSubject">
        <div class="mb-3">
          <label for="subject_name" class="form-label">Subject Name</label>
          <input type="text" v-model="subject.s_name" id="subject_name" class="form-control" placeholder="Subject Name" required/>
    </div>
    <div class="mb-3">
          <label for="subject_desc" class="form-label">Subject Description</label>
          <textarea v-model="subject.s_desc" class="form-control" id="subject_desc" placeholder="Subject Description" required></textarea>
    </div>
    <div class="d-flex justify-content-center mt-3">
          <button type="submit" class="btn btn-success">Add Subject</button>
    </div>
    </form>
    </div>
  </template>
  
  <script>
  import AdminNavbar from "./navbar.vue";
  
  export default {
    name: "add_subject",
    components: {
      AdminNavbar,
    },
    data() {
      return {
        subject: {
          s_name: "", // Updated to match API expectation
          s_desc: "", // Updated to match API expectation
        },
      };
    },
    methods: {
      async addSubject() {
        try {
          const response = await fetch("http://127.0.0.1:5000/admin/create_sub", {
            method: "POST",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify(this.subject),
          });
  
          if (!response.ok) {
            throw new Error(`Error: ${response.statusText}`);
          }
  
          alert("Subject added successfully!");
          
          // Clear input fields after submission
          this.subject.s_name = "";
          this.subject.s_desc = "";
        } catch (error) {
          console.error("Failed to add subject:", error);
          alert("Failed to add subject.");
        }
      },
    },
  };
  </script>
  
  <style>
  /* Add your styles here */
  </style>
  