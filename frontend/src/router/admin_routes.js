
import admin_summary from '../components/admin/admin_summary.vue';
import admin_home from '../components/admin/home.vue';
import admin_login from '../components/admin/admin_login.vue'
const admin_routes = [
    {
        path:'/admin/login',
        component:admin_login
    },
    {
        path: '/admin/summary',
        component: admin_summary
    },
    {
        path:'/admin/home',
        component:admin_home
    },

    // {
    //     path:'/admin/admin_user',
    //     component:manage_user
    // },
    // {
    //     path:'/admin/admin_quiz',
    //     component:admin_quiz
    // }
];
export default admin_routes;