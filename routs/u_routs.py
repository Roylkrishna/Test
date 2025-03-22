from flask import Blueprint,request,jsonify  # type: ignore
from models import db
from routs.functions import *
from models import User,Subject,Chapter,Quiz,Question,Score

user_bp=Blueprint('user',__name__)



#___________________Registering Users__________________________
@user_bp.route("/register",methods=["POST"])
def user_registration():
    u=request.get_json()
    if not u or 'u_name' not in u or 'u_password' not in u:
        return '', 400
    u_name=u['u_name']
    u_pass=u['u_password']
    u_mail=u['u_mail']
    u_phone=u['u_phone']
    us=User(u_name=u_name,u_pass=u_pass,u_email=u_mail,u_phone=u_phone)
    db.session.add(us)
    db.session.commit()
    return '',201

#__________________Login___________________________________
@user_bp.route("/login", methods=["POST"])
def login():
    data=request.get_json()
    u=User.query.filter(User.u_email==data["u_mail"]).first()
    if u and u.u_pass==data["u_password"]:
        return jsonify({"u_id":u.u_id}),200
    return jsonify({"message":"Failed to Login"}),401

#____________________All Subjects_____________________
@user_bp.route("/subjects",methods=["GET"])
def subjects():
    return get_subs()
#_________________Getting Subject by Subject ID______________________
@user_bp.route("/<int:s_id>/subject", methods=["GET"])
def get_subject(s_id):
    sub=Subject.query.get(s_id)
    return jsonify({"s_id":sub.s_id,"s_name":sub.s_name,"s_desc":sub.s_desc})



#_______________________Getting Chapter by Subject ID_______________
@user_bp.route("/<int:s_id>/sub_chaps",methods=["GET"])
def sub_chaps(s_id):
    return chapters(s_id)

#__________________________Getting Chapter by Chapter ID_____________________
@user_bp.route("/<int:c_id>/chapter",methods=["GET"])
def chapter(c_id):
    c=Chapter.query.get(c_id)
    chapter={
        'c_id':c.c_id,
        'c_name':c.c_name,
        'c_desc':c.c_desc,
        'c_sub':{'s_id':c.c_sub.s_id,'s_name':c.c_sub.s_name,'s_desc':c.c_sub.s_desc} if c.c_sub else None
    }
    return jsonify(chapter),200  

#_________________Getting Quiz by Chapter ID_______________
@user_bp.route("/<int:c_id>/chap_quizzes",methods=["GET"])
def chap_quizzes(c_id):
    return quizzes(c_id)


    # ______________________Getting All Questions by quiz ID____________________
@user_bp.route("/<int:quiz_id>/quiz_questions", methods=["GET"])
def all_questions(quiz_id):
    quiz=Quiz.query.get(quiz_id)
    if not quiz:
        return "Quiz not found", 404
    if quiz.questions:
        questions=quiz.questions
    else:
        questions=[]
    q_list=[
        {
    'question_id':q.qu_id,
    'stat':q.qu_stat,
    'op1':q.qu_op_1,
    'op2':q.qu_op_2,
    'op3':q.qu_op_3,
    'op4':q.qu_op_4
        } 
    for q in questions]
    return jsonify(q_list),200

    #________________ Getting Quiz by Quiz ID______________
@user_bp.route("/<int:q_id>/quiz")
def quiz_by_id(q_id):
    q=Quiz.query.get(q_id)
    if q.questions:
        questions=len(q.questions)
    else:
        questions=0
    q_id=q.q_id
    q_name=q.q_name
    q_date=q.q_date.isoformat()
    q_time=q.q_time
    q_chap_id=q.q_chap_id
    q_sub_id=q.q_sub_id
    q_level=q.q_level
    quiz={"q_id":q_id,"questions":questions,"q_name":q_name,"q_date":q_date,"q_time":q_time,"q_chap_id":q_chap_id,"q_sub_id":q_sub_id,"q_level":q_level}
    return jsonify(quiz),200

#___________________________Submitting the Quiz______________________
@user_bp.route("/<int:u_id>/<int:q_id>/quiz_submit",methods=["POST"])
def quiz_submit(u_id,q_id):
    res=request.get_json()
    if not res:
        return jsonify({"message":"JSON data not Found"}),400
    quiz=Quiz.query.get(q_id)
    score=0
    questions=quiz.questions
    for q in questions:
        if q.qu_right_op==res[str(q.qu_id)]:
            score+=1
    response=Response(u_id=u_id,q_id=q_id,response=res,score=score)
    db.session.add(response)
    db.session.commit()
    #return quiz_score(q_id)
    return jsonify({"score":score}),200

#___________________________Attemted Quiz_______________________________
@user_bp.route("/<int:u_id>/attempted_quizzes")
def attempted_quiz(u_id):
    u=User.query.get(u_id)
    def quiz_by_id(q_id):
        q = Quiz.query.get(q_id)
        if not q:  # Handle missing quiz
            return None

        return {
            "q_id": q.q_id,
            "q_name": q.q_name,
            "q_date": q.q_date.isoformat(),
            "q_time": q.q_time,
            "q_chap_id": q.q_chap_id,
            "q_sub_id": q.q_sub_id,
            "q_level": q.q_level,
            "questions": len(q.questions) if q.questions else 0
            }
    quizzes = []
    for r in u.responses:
        quiz = quiz_by_id(r.q_id)  
        if quiz:
            quiz["score"] = r.score  
            quizzes.append(quiz)

    return jsonify(quizzes), 200

#_________________Fetcing Attempted Daat______________________________
@user_bp.route("/<int:u_id>/responses")
def responses(u_id):
    attempted_quiz=[]
    r=Response.query.all()
    for res in r:
        if res.u_id==u_id:
            attempted_quiz.append(res.q_id)
    return jsonify(attempted_quiz),200


#______________Getting Attempted Quizzes_______________
@user_bp.route("/<int:u_id>/attempted_quizzes",methods=["GET"])
def all_quizzes(u_id):
    r=Response.query.all()
    aq=[]
    for i in r:
        if i.u_id==u_id:
            aq.append(i.q_id)
    quizzes=Quiz.query.all()
    def sub(s_id):
        s=Subject.query.get(s_id)
        return str(s.s_name)
    q_list=[{
        'q_name':q.q_name,
        'q_sub_id':q.q_sub_id,
        'q_sub':sub(q.q_sub_id),
        'questions':len(q.questions),
        'q_id':q.q_id,
        'q_date': q.q_date.isoformat() if q.q_date else None, 
        'q_time': q.q_time,
        'q_chapter':{'c_id':q.q_chap_id,'c_name':q.q_chap.c_name,'c_desc':q.q_chap.c_desc} if q.q_chap else None,
        'q_level':q.q_level
    } for q in quizzes if q.q_id in aq]
    return jsonify(q_list),200