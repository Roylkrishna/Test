<template>
  <AdminNavbar />
  <h1>Edit Subject</h1>
  <div class="form">
    <form @submit.prevent="editSubject">
      <div class="mb-3">
        <label for="subject_name" class="form-label">Subject Name</label>
        <input type="text" v-model="subject.s_name" id="subject_name" class="form-control" required />
      </div>
      <div class="mb-3">
        <label for="subject_desc" class="form-label">Subject Description</label>
        <textarea v-model="subject.s_desc" class="form-control" id="subject_desc" required></textarea>
      </div>
      <div class="d-flex justify-content-center mt-3">
        <button type="submit" class="btn btn-success">Edit Subject</button>
      </div>
    </form>
  </div>
</template>

<script>
import AdminNavbar from "./navbar.vue";

export default {
  name: "edit_subject",
  components: {
    AdminNavbar,
  },
  data() {
    return {
      subject: {
        s_name: "",
        s_desc: "",
      },
    };
  },
  mounted() {
    this.fetchSubject();
  },
  methods: {
    async editSubject() {
      try {
        const sub_id = this.$route.params.id;
        const response = await fetch(`http://127.0.0.1:5000/admin/${sub_id}/edit_sub`, {
          method: "PUT",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify(this.subject),
        });

        if (!response.ok) {
          throw new Error(`Error: ${response.statusText}`);
        }

        alert("Subject Edited successfully!");
        this.$router.push("/admin/home"); // Redirect back to subjects list
      } catch (error) {
        console.error("Failed to edit subject:", error);
        alert("Failed to edit subject.");
      }
    },

    async fetchSubject() {
      const sub_id = this.$route.params.id;
      try {
        const response = await fetch(`http://127.0.0.1:5000/admin/${sub_id}/subject`);
        if (!response.ok) {
          throw new Error("Failed to fetch Subject Data");
        }
        this.subject = await response.json();
      } catch (error) {
        console.error("Error in fetching Subject", error);
      }
    },
  },
};
</script>

<style>
/* Add your styles here */
</style>
