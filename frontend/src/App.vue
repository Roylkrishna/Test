<script setup>
import { ref, onMounted } from "vue";

const message = ref("Loading...");

onMounted(async () => {
    const response = await fetch("http://127.0.0.1:5000/");
    const data = await response.json();
    message.value = data.message;
});
</script>

<template>
    <div>
        <h1>{{ message }}</h1>
    </div>
</template>
