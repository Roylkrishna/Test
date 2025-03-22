
import admin_summary from '../components/admin/admin_summary.vue';
import admin_home from '../components/admin/home.vue';
import admin_login from '../components/admin/admin_login.vue';
import add_subject from '../components/admin/add_subject.vue';
import edit_subject from '../components/admin/edit_subject.vue';
import quizzes from '../components/admin/quizzes.vue';
import add_quiz from '../components/admin/add_quiz.vue';
import edit_quiz from '../components/admin/edit_quiz.vue';
import add_chapter from '@/components/admin/add_chapter.vue';
import sub_chapters from '../components/admin/sub_chapters.vue';
import edit_chapter from '../components/admin/edit_chapter.vue';
import chap_quizzes from '@/components/admin/chap_quizzes.vue';
import view_quiz from '@/components/admin/view_quiz.vue';
import add_question from '@/components/admin/add_question.vue';
import edit_question from '@/components/admin/edit_question.vue';
import search_quizzes from '../components/admin/search_quizzes.vue';

const admin_routes = [
    { path:'/admin/login', component:admin_login },
    { path: '/admin/summary', component: admin_summary },
    { path:'/admin/home', component:admin_home },
    { path:'/admin/add_subject', component:add_subject },
    { path:"/admin/:id/edit_subject", component:edit_subject },
    { path:"/admin/:id/edit_quiz", component:edit_quiz },
    { path:"/admin/add_quiz", component:add_quiz },
    { path:"/admin/quizzes", component:quizzes },
    { path:'/admin/add_chapter', component:add_chapter },
    { path:'/admin/:sub_id/sub_chapters', component:sub_chapters },
    { path: '/admin/:c_id/edit_chapter', component:edit_chapter},
    { path:'/admin/:c_id/chap_quizzes', component:chap_quizzes},
    { path: '/admin/:q_id/view_quiz', component:view_quiz},
    { path:'/admin/:q_id/add_question',component:add_question},
    { path: '/admin/:quiz_id/:question_id/edit_question', component:edit_question},
    { path: '/admin/search_quizzes', component:search_quizzes}

];
export default admin_routes;