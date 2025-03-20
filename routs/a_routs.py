from flask import Blueprint,jsonify,request # type: ignore
from models import db
from models import User,Subject,Chapter,Quiz,Question,Score
from datetime import date
from routs.functions import *
from flask_jwt_extended import JWTManager,create_access_token,jwt_required,get_jwt_identity  # type: ignore

admin_bp=Blueprint('admin',__name__)

#____________________Login__________________________

@admin_bp.route("/login",methods=["POST"])
def login():
    data=request.get_json()
    ad=Admin.query.get(1)
    if data["username"]==ad.name and data['password']==ad.password:
        #token=create_access_token(identity={"username":"Dev","role":"admin"})
        return jsonify({"message":"Login Successful"}),200
    return jsonify({"error":"Invalid Credentials"}),401
#__________________Subject__________________________
    
    #______________Creating new Subject____________

@admin_bp.route("/create_sub",methods=["POST"])
#@role_required("admin")
def create_subject():
    sub=request.get_json()
    if not sub or 's_name' not in sub or 's_desc' not in sub:
        return '', 400
    s_name=sub['s_name']
    s_desc=sub['s_desc']
    new_sub=Subject(s_name=s_name,s_desc=s_desc)
    db.session.add(new_sub)
    db.session.commit()
    return '',201
    
    #____________Editing Subject____________________

@admin_bp.route("/<int:s_id>/edit_sub",methods=["PUT"])
#@role_required("admin")
def edit_sub(s_id):
    sub=request.get_json()
    s=Subject.query.get(s_id)
    if not s:
        return jsonify({"error":"Subject not Found"}), 404
    if not sub:
        return jsonify({"error":"Subject not Found"}), 404
    s.s_name=sub.get('s_name',s.s_name)
    s.s_desc=sub.get('s_desc',s.s_desc)
    db.session.commit()
    return '',200


#________________Getting all Data for Admin Summary__________________
@admin_bp.route("/summary")
def summary():
    users=User.query.all()
    chapters=Chapter.query.all()
    subjects=Subject.query.all()
    quizzes=Quiz.query.all()
    questions=Question.query.all()
    scores=Score.query.all()
    data={
        "user":len(users), "chapters":len(chapters),"subjects":len(subjects),"quizzes":len(quizzes),
        "questions":len(questions),"scores":len(scores)
    }
    return jsonify(data),200


    #________________________Getting All Subjects________
@admin_bp.route("/subjects",methods=['GET'])
def subjects():
    return get_subs()

    #_____________________Getting Subject from subject ID______________
@admin_bp.route("/<int:s_id>/subject", methods=["GET"])
def get_subject(s_id):
    sub=Subject.query.get(s_id)
    return jsonify({"s_id":sub.s_id,"s_name":sub.s_name,"s_desc":sub.s_desc})


    #__________________Deleting Subject_______________________
@admin_bp.route("/<int:s_id>/delete_subject",methods=["DELETE"])
def delete_subject(s_id):
    return del_sub(s_id)

#______________________Chapeter___________________________

    #___________________Adding new Chapter_________________

@admin_bp.route("/<int:s_id>/add_chapter",methods=["POST"])
def add_chapter(s_id):
    c=request.get_json()
    if not c or 'c_name' not in c or 'c_desc' not in c :
        return '', 400
    c_name=c['c_name']
    c_desc=c['c_desc']
    chapter=Chapter(c_name=c_name,c_sub_id=s_id,c_desc=c_desc)
    db.session.add(chapter)
    db.session.commit()
    return '',201

    #__________________Editing Chapter____________________

@admin_bp.route("/<int:c_id>/edit_chapter",methods=["PUT"])
def edit_chapter(c_id):
    c=request.get_json()
    ch=Chapter.query.get(c_id)
    if not c :
        return '', 400
    ch.c_name=c.get('c_name',ch.c_name)
    ch.c_desc=c.get('c_desc',ch.c_desc)
    ch.c_sub_id=c.get('c_sub_id',ch.c_sub_id)
    db.session.commit()
    return '',201
    #__________________Getting Chapter by Chapetr id____________________
@admin_bp.route("/<int:c_id>/chapter",methods=["GET"])
def chapter(c_id):
    c=Chapter.query.get(c_id)
    chapter={
        'c_id':c.c_id,
        'c_name':c.c_name,
        'c_desc':c.c_desc,
        'c_sub':{'s_id':c.c_sub.s_id,'s_name':c.c_sub.s_name,'s_desc':c.c_sub.s_desc} if c.c_sub else None
    }
    return jsonify(chapter),200  
    #_______________Getting Chapters____________________
@admin_bp.route("/all_chaps",methods=["GET"])
def all_chaps():
    chaps=Chapter.query.all()
    c_list=[{
        'c_id':c.c_id,
        'c_name':c.c_name,
        'c_desc':c.c_desc,
        'c_sub':{'s_id':c.c_sub.s_id,'s_name':c.c_sub.s_name,'s_desc':c.c_sub.s_desc} if c.c_sub else None
        } for c in chaps]
    return jsonify(c_list),200

    #_______________________Getting Chapter by Subject ID_______________
@admin_bp.route("/<int:s_id>/sub_chaps",methods=["GET"])
def sub_chaps(s_id):
    return chapters(s_id)
    #________________________Deleting Chapter____________________________
@admin_bp.route("/<int:c_id>/delete_chapter",methods=["DELETE"])
def delete_chapter(c_id):
    return del_chap(c_id)


#__________________Quiz______________________________

    #______________Add new Quiz______________________

@admin_bp.route("/<int:c_id>/add_quiz",methods=["POST"])
def add_quiz(c_id):
    q=request.get_json()
    if not q or 'date' not in q or 'q_time' not in q or 'q_level' not in q:
        return '',400
    q_chap_id=c_id
    d=q['date']
    yy=int(d['yy'])
    mm=int(d['mm'])
    dd=int(d['dd'])
    q_name=q['q_name']
    q_date=date(yy,mm,dd)
    q_time=int(q['q_time'])
    q_level=q['q_level']
    c=Chapter.query.get(c_id) 
    q_sub_id=c.c_sub_id
    quiz1=Quiz(q_name=q_name,q_chap_id=q_chap_id,q_date=q_date,q_time=q_time,q_sub_id=q_sub_id,q_level=q_level)
    db.session.add(quiz1)
    db.session.commit()
    return '',201

    #___________________Edit Quiz___________________________________

@admin_bp.route("/<int:q_id>/edit_quiz",methods=["PUT"])
def edit_quiz(q_id):
    qu=Quiz.query.get(q_id)
    q=request.get_json()
    if not q:
        return '',400
    qu.q_name=q.get('q_name',qu.q_name)
    qu.q_chap_id=q.get('q_chap_id',qu.q_chap_id)
    qu.q_time=q.get('q_time',qu.q_time)
    qu.q_level=q.get('q_level',qu.q_level)
    #c=Chapter.query.get(c_id)
    qu.q_sub_id=q.get('sub_id',qu.q_sub_id)
    db.session.commit()
    return '',201


    #________________ Getting Quiz by Quiz ID______________
@admin_bp.route("/<int:q_id>/quiz")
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
    #________________________Getting All Quizzes___________________
@admin_bp.route("/all_quizzes",methods=["GET"])
def all_quizzes():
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
    } for q in quizzes]
    return jsonify(q_list),200
    
    #_________________Getting Quiz by Chapter ID_______________
@admin_bp.route("/<int:c_id>/chap_quizzes")
def chap_quizzes(c_id):
    return quizzes(c_id)

    #_________________Deleting Quiz_______________________________
@admin_bp.route("/<int:q_id>/delete_quiz",methods=["DELETE"])
def delete_quiz(q_id):
    return del_quiz(q_id)

#_____________________________ Question_____________________________

    # ______________________Getting All Questions by quiz ID____________________
@admin_bp.route("/<int:quiz_id>/quiz_questions", methods=["GET"])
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
    'op4':q.qu_op_4,
    'r_op':q.qu_right_op
        } 
    for q in questions]
    return jsonify(q_list),200

    #________________Getting Question by Question ID______________
@admin_bp.route("/<int:question_id>/question", methods=["GET"])
def questions(question_id):
    q=Question.query.get(question_id)
    if not q:
        return "Questiob not found", 404
    ques={
    'question_id':q.qu_id,
    'stat':q.qu_stat,
    'op1':q.qu_op_1,
    'op2':q.qu_op_2,
    'op3':q.qu_op_3,
    'op4':q.qu_op_4,
    'r_op':q.qu_right_op
        } 
    return jsonify(ques),200

    #____________________Adding Question___________________
    
@admin_bp.route("/<int:q_id>/add_question",methods=["POST"])
def add_question(q_id):
    qus=request.get_json()
    if not qus or 'qu_stat' not in qus or 'op1' not in qus or 'op2' not in qus or 'op3' not in qus or 'op4' not in qus or 'r_op' not in qus:
        return '',400
    quiz_id=q_id
    stat=qus['qu_stat']
    op1=qus['op1']
    op2=qus['op2']
    op3=qus['op3']
    op4=qus['op4']
    r_op=qus['r_op']
    ques=Question(qu_quiz_id=quiz_id,qu_stat=stat,qu_op_1=op1,qu_op_2=op2,qu_op_3=op3,qu_op_4=op4,qu_right_op=r_op)
    db.session.add(ques)
    db.session.commit()
    return '', 201

    #_______________________Edit Question_________________________

@admin_bp.route("/<int:ques_id>/edit_question",methods=["PUT"])
def edit_question(ques_id):
    qus=request.get_json()
    if not qus or 'stat' not in qus or 'op1' not in qus or 'op2' not in qus or 'op3' not in qus or 'op4' not in qus or 'r_op' not in qus:
        return '',400
    ques=Question.query.get(ques_id)
    ques.qu_stat=qus.get('stat',ques.qu_stat)
    ques.qu_op_1=qus.get('op1',ques.qu_op_1)
    ques.qu_op_1=qus.get('op2',ques.qu_op_2)
    ques.qu_op_1=qus.get('op3',ques.qu_op_3)
    ques.qu_op_1=qus.get('op4',ques.qu_op_4)
    ques.qu_right_op=qus.get('r_op',ques.qu_right_op)
    db.session.commit()
    return '', 201

    #_____________________Delete Question______________________________

@admin_bp.route("/<int:qu_id>/delete_question",methods=["DELETE"])
def delete_question(qu_id):
    return del_question(qu_id)

#_______________________Users__________________________
    #__________________Getting All Users_______________

@admin_bp.route("/users",methods=['GET'])
def get_user():
    users=User.query.all()
    users_list=[{'u_id':u.u_id,'u_name':u.u_name,'u_email':u.u_mail,'u_phone':u.u_phone} for u in users]
    return jsonify(users_list),200