import {createRouter, createWebHistory } from 'vue-router';
import home from '../components/Home.vue';
import user_routes from './user_routes';
import admin_routes from './admin_routes';
const routes = [
    {
        path: '/',
        component: home
    },
    ...admin_routes,
    ...user_routes
];
const router = createRouter({
    history: createWebHistory(),
    routes
});

export default router;