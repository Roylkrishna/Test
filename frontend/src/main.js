import './assets/main.css'

import { createApp } from 'vue'
import App from './App.vue'
import router from './router/main_routes'

// createApp(App).mount('#app')
const app=createApp(App)
app.use(router)
app.mount('#app')