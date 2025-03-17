from flask_sqlalchemy import SQLAlchemy # type: ignore 
from datetime import date
db=SQLAlchemy()

class Admin(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    name=db.Column(db.String(),nullable=False)
    password=db.Column(db.String(),nullable=False)
    
    def create_admin():
        a=Admin(name="Dev",password="1234")
        db.session.add(a)
        db.session.commit()

class User(db.Model):
    u_id=db.Column(db.Integer(),primary_key=True)
    u_name=db.Column(db.String(50),nullable=False)
    u_pass=db.Column(db.String(50),nullable=False)
    u_email=db.Column(db.String(50),default="No Email")
    u_phone=db.Column(db.Integer(), default=None)
    status=db.Column(db.String(),default="OK")

class Subject(db.Model):
    s_id=db.Column(db.Integer(),primary_key=True)
    s_name=db.Column(db.String(50),nullable=False,unique=True)
    s_desc=db.Column(db.String(200),default="This is an Inmportant Subject")

class Chapter(db.Model):
    c_id=db.Column(db.Integer(),primary_key=True)
    c_name=db.Column(db.String(50),nullable=False,unique=True)
    c_desc=db.Column(db.String(200),default="This is an Inmportant Chapter")
    c_sub_id =db.Column(db.Integer(),db.ForeignKey('subject.s_id'))
    c_sub=db.relationship('Subject',backref=db.backref('chapters'))

class Quiz(db.Model):
    q_id=db.Column(db.Integer(),primary_key=True)
    q_name=db.Column(db.String(),nullable=False)
    q_chap_id=db.Column(db.Integer(),db.ForeignKey('chapter.c_id'))
    q_date=db.Column(db.Date(),nullable=False)
    q_time=db.Column(db.Integer(),nullable=False)
    q_sub_id=db.Column(db.Integer(),db.ForeignKey('subject.s_id'))
    q_chap=db.relationship('Chapter',backref=db.backref('quizzes'))
    q_level=db.Column(db.String(20),nullable=False)

class Question(db.Model):
    qu_id=db.Column(db.Integer(),primary_key=True)
    qu_quiz_id=db.Column(db.Integer(),db.ForeignKey('quiz.q_id'))
    qu_quiz=db.relationship('Quiz',backref=db.backref('questions'))
    qu_stat=db.Column(db.String(500),nullable=False)
    qu_op_1=db.Column(db.String(100),nullable=False)
    qu_op_2=db.Column(db.String(100),nullable=False)
    qu_op_3=db.Column(db.String(100),nullable=False)
    qu_op_4=db.Column(db.String(100),nullable=False)
    qu_right_op=db.Column(db.Integer(),nullable=False)

class Score(db.Model):
   s_id=db.Column(db.Integer(),primary_key=True)
   s_q_id=db.Column(db.Integer(),db.ForeignKey('quiz.q_id'))
   s_u_id=db.Column(db.Integer(),db.ForeignKey('user.u_id'))
   s_time=db.Column(db.Date(),nullable=False)
   scr=db.Column(db.Integer(),nullable=False)


class Response(db.Model):
    r_id=db.Column(db.Integer(),primary_key=True)
    u_id=db.Column(db.Integer(),db.ForeignKey('user.u_id'),nullable=False)
    q_id=db.Column(db.Integer(), db.ForeignKey('quiz.q_id'),nullable=False)
    response=db.Column(db.JSON(),nullable=False)
    score=db.Column(db.Integer(),nullable=False)
    user=db.relationship('User',backref=db.backref('responses'))
    quiz=db.relationship('Quiz',backref=db.backref('responses'))