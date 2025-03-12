from flask import Blueprint,request,jsonify  # type: ignore
from models import db
from routs.functions import *
from models import User,Subject,Chapter,Quiz,Question,Score

user_bp=Blueprint('user',__name__)
#___________________Registering Users__________________________
@user_bp.route("/register",methods=["POST"])
def user_registration():
    u=request.get_json()
    if not u or 'name' not in u or 'password' not in u:
        return '', 400
    u_name=u['name']
    u_pass=u['password']
    us=User(u_name=u_name,u_pass=u_pass)
    db.session.add(us)
    db.session.commit()
    return '',201

#____________________All Subjects_____________________
@user_bp.route("/subjects",methods=["GET"])
def subjects():
    return get_subs()
#_______________________Getting Chapter by Subject ID_______________
@user_bp.route("/<int:s_id>/sub_chaps",methods=["GET"])
def sub_chaps(s_id):
    return chapters(s_id)

#_________________Getting Quiz by Chapter ID_______________
@user_bp.route("/<int:c_id>/chap_quizzes",methods=["GET"])
def chap_quizzes(c_id):
    return quizzes(c_id)

#_________________Quiz Info_________________________
@user_bp.route("/<int:q_id>/q_info",methods=["GET"])
def q_info(q_id):
    q=Quiz.query.get(q_id)
    if not q:
        return "Quiz not Found",404
    return jsonify({
        'q_id':q.q_id,
        'q_date': q.q_date.isoformat() if q.q_date else None,  # Convert to ISO format
        'q_time': q.q_time,
        'q_sub':{'s_id':q.q_subs.s_id,'s_name':q.q_subs.s_name,'s_desc':q.q_subs.s_desc} if q.q_subs else None,
        'q_level':q.q_level
    }),200

@user_bp.route("/<int:u_id>/<int:q_id>/quiz_submit",methods=["POST"])
def quiz_submit(u_id,q_id):
    res=request.get.json()
    if not res:
        return jsonify({"message":"JSON data not Found"}),400
    quiz=Quiz.query.get(q_id)
    score=0
    questions=quiz.questions
    for q in questions:
        if q.qu_right_op==int(res[str(q.qu_id)]):
            score+=1
    response=Response(u_id=u_id,q_id=q_id,response=res,score=score)
    db.session.add(response)
    db.session.commit()
