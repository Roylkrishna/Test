from flask import Blueprint,jsonify
from models import Subject

sub_bp=Blueprint('sub',__name__)
@sub_bp.route("/subjects",methods=['GET'])
def get_subs():
    subs=Subject.query.all()
    sub_list=[{'sub_id':s.s_id,'sub_name':s.s_name,'description':s.s_desc} for s in subs]
    return jsonify(sub_list),200