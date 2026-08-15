from . import db
from flask_login import UserMixin
from sqlalchemy.sql import func

class User(db.Model, UserMixin):
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(150), unique=True)
    fruit_password = db.Column(db.String(150))
    name = db.Column(db.String(150))
    team = db.Column(db.String(150))
    contributions = db.Column(db.Integer, default=0)

class Program(db.Model):
    program_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
    specialty = db.Column(db.String(150))
    region = db.Column(db.String(150))
    state = db.Column(db.String(150))
    host_institution = db.Column(db.String(150))
    program_name = db.Column(db.String(150))
    website = db.Column(db.String(150))
    # program_type = db.Column(db.String(150))
    fellowship_guarunteed = db.Column(db.Boolean)
    fellowship_description = db.Column(db.String(150))
    protected_time = db.Column(db.String(150))
    completed = db.Column(db.Boolean, default=False)
    notes = db.Column(db.String(150))
    review_flag = db.Column(db.Boolean, default=False)
    prog_pstp = db.Column(db.Boolean, default=False)
    prog_starr = db.Column(db.Boolean, default=False)
    prog_cat = db.Column(db.Boolean, default=False)
    prog_fellowship = db.Column(db.Boolean, default=False)
    prog_other = db.Column(db.String(150))

class Contact(db.Model):
    contact_id = db.Column(db.Integer, primary_key=True)
    program_id = db.Column(db.Integer, db.ForeignKey('program.program_id'))
    name = db.Column(db.String(150))
    email = db.Column(db.String(150))
    position = db.Column(db.String(150))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))