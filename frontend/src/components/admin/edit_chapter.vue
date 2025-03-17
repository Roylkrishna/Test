<template>
    <AdminNavbar />
    <h1>Edit Chapter</h1>
    <div class="form">
      <form @submit.prevent="editChapter">
        <div class="mb-3">
          <label for="chapter_name" class="form-label">Chapter Name</label>
          <input type="text" v-model="chapter.c_name" id="chapter_name" class="form-control" required />
        </div>
  
        <div class="mb-3">
          <label for="chapter_desc" class="form-label">Chapter Description</label>
          <textarea v-model="chapter.c_desc" class="form-control" id="chapter_desc" required></textarea>
        </div>
  
        <div class="mb-3">
          <label for="c_sub_id" class="form-label">Select Subject</label>
          <select v-model="chapter.c_sub_id" class="form-control" id="c_sub_id" required>
            <option disabled value="">-- Select Subject --</option>
            <option v-for="subject in subjects" :key="subject.sub_id" :value="subject.sub_id">
              {{ subject.sub_name }}
            </option>
          </select>
        </div>
  
        <div class="d-flex justify-content-center mt-3">
          <button type="submit" class="btn btn-success">Update Chapter</button>
        </div>
      </form>
    </div>
  </template>
  
  <script>
  import AdminNavbar from "./navbar.vue";
  
  export default {
    name: "edit_chapter",
    components: {
      AdminNavbar,
    },
    data() {
      return {
        chapter: {
          "c_name": "",
          "c_desc": "",
          "c_sub_id": null,
        },
        subjects: [],
      };
    },
    mounted() {
      this.fetchSubjects().then(() => {
        this.fetchChapter();
      });
    },
    methods: {
      async fetchSubjects() {
        try {
          const response = await fetch("http://127.0.0.1:5000/admin/subjects");
          if (!response.ok) {
            throw new Error("Failed to fetch subjects");
          }
          this.subjects = await response.json();
        } catch (error) {
          console.error("Error fetching subjects:", error);
        }
      },
  
      async fetchChapter() {
        const c_id = this.$route.params.c_id;
        try {
          const response = await fetch(`http://127.0.0.1:5000/admin/${c_id}/chapter`);
          if (!response.ok) {
            throw new Error("Failed to fetch chapter data");
          }
          this.chapter = await response.json();
        } catch (error) {
          console.error("Error fetching chapter:", error);
        }
      },
  
      async editChapter() {
        const c_id = this.$route.params.c_id;
        try {
          const response = await fetch(`http://127.0.0.1:5000/admin/${c_id}/edit_chapter`, {
            method: "PUT",
            headers: {
              "Content-Type": "application/json",
            },
            body: JSON.stringify(this.chapter),
          });
  
          if (!response.ok) {
            throw new Error(`Error: ${response.statusText}`);
          }
  
          alert("Chapter updated successfully!");
          this.$router.push(`/admin/${this.chapter.c_sub_id}/sub_chapters`);
        } catch (error) {
          console.error("Failed to update chapter:", error);
          alert("Failed to update chapter.");
        }
      },
    },
  };
  </script>
  
  