import user_login from '../components/user/User_login.vue';
import user_signup from '../components/user/User_signup.vue';
import user_home from '../components/user/home.vue';
import user_sub_chapters from '../components/user/sub_chapters.vue';
import user_chap_quizzes from '../components/user/user_chap_quizzes.vue';
import user_view_quiz from '../components/user/user_view_quiz.vue';
import user_quizzes from '../components/user/user_quizzes.vue'

const user_routes = [
    { path: '/user/login', component: user_login},
    { path :'/user/signup', component: user_signup, },
    { path :'/user/:u_id/home', component:user_home},
    { path :'/user/:u_id/:sub_id/sub_chapters', component:user_sub_chapters},
    { path :'/user/:u_id/:c_id/user_chap_quizzes', component:user_chap_quizzes},
    { path : '/user/:u_id/:q_id/user_view_quiz', component:user_view_quiz},
    { path : '/user/:u_id/user_quizzes', component:user_quizzes}
];
export default user_routes;