from models import *
from flask import jsonify # type: ignore
from flask_jwt_extended import jwt_required,get_jwt_identity #type:ignore


def del_sub(s_id):
    s=Subject.query.get(s_id)
    if not s:
        return '',404
    db.session.delete(s)
    db.session.commit()
    return '', 204


def del_chap(c_id):
    c=Chapter.query.get(c_id)
    if not c:
        return '',404
    for q in c.quizzes:
        del_quiz(q.q_id)
    db.session.delete(c)
    db.session.commit()
    return "Chapter Deleted Successfuly", 204

def del_quiz(q_id):
    quiz=Quiz.query.get(q_id)
    if not quiz:
        return "Quiz not Found",404
    for q in quiz.questions:
        db.session.delete(q)
    db.session.delete(quiz)
    db.session.commit()
    return '',204

def del_question(q_id):
    q=Question.query.get(q_id)
    if not q:
        return '', 404
    db.session.delete(q)
    db.session.commit()
    return '', 204

def del_sub(s_id):
    s=Subject.query.get(s_id)
    if not s:
        return "Subject not Found", 404
    for c in s.chapters:
        del_chap(c.c_id)
    db.session.delete(s)
    db.session.commit()
    return "Subject DELETED Successfult",204

def get_subs():
    subs=Subject.query.all()
    sub_list=[{'sub_id':s.s_id,'sub_name':s.s_name,'description':s.s_desc, 'chaps':len(s.chapters), } for s in subs]
    return jsonify(sub_list),200

def chapters(s_id):
    s=Subject.query.get(s_id)
    chaps=s.chapters
    c_list=[{
        'c_qs':len(c.quizzes),
        'c_id':c.c_id,
        'c_name':c.c_name,
        'c_desc':c.c_desc,
        'c_sub':{'s_id':c.c_sub.s_id,'s_name':c.c_sub.s_name,'s_desc':c.c_sub.s_desc} if c.c_sub else None
        } for c in chaps]
    return jsonify(c_list),200

def quizzes(c_id):
    c=Chapter.query.get(c_id)
    qs=c.quizzes
    q_list=[{
        'q_name':q.q_name,
        'q_sub_id':q.q_sub_id,
        'questions':len(q.questions),
        'q_id':q.q_id,
        'q_date': q.q_date.isoformat() if q.q_date else None,  # Convert to ISO format
        'q_time': q.q_time,
        'q_chapter':{'c_id':q.q_chap_id,'c_name':q.q_chap.c_name,'c_desc':q.q_chap.c_desc} if q.q_chap else None,
        'q_level':q.q_level
    } for q in qs]
    return jsonify(q_list),200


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

def role_required(role):
    def wrapper(fn):
        @jwt_required()
        def decorater(*args,**kwargs):
            if get_jwt_identity['role']!=role:
                return jsonify({"error":"Not allowed"}),403
            return fn(*args,**kwargs)
        return decorater
    return wrapper
