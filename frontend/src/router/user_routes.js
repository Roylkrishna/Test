import user_login from '../components/user/user_login.vue';
import user_signup from '../components/user/User_signup.vue';
const user_routes = [
    {
        path: '/user/login',
        component: user_login
    },
    {
        path :'/user/signup',
        component: user_signup,
    }
];
export default user_routes;