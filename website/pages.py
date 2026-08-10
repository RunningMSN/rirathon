from flask import Blueprint, render_template, request, flash, jsonify
from flask_login import login_required, current_user
from . import db
from .models import Program, Contact, User
from .settings import RESIDENCY_OPTIONS, REGIONS, PROGRAM_TYPES, STATES
import json
import random
import pandas as pd

pages = Blueprint('pages', __name__)


@pages.route('/', methods=['GET', 'POST'])
@login_required
def home():
    if request.method == 'POST':
        
        new_program = Program(user_id =current_user.id,
                              specialty=request.form.get(f"specialty"),
                              state=STATES[request.form.get(f"state")],
                              region=REGIONS[STATES[request.form.get(f"state")]],
                              host_institution=request.form.get(f"host_inst"),
                              program_name=request.form.get(f"prog_name"),
                              website=request.form.get(f"website"),
                              program_type=request.form.get(f"residency_type"),
                              protected_time=request.form.get(f"protectedTime"),
                              notes=request.form.get(f"notes"),
                              completed=True
                              )
        if request.form.get('fellowCheck'):
            new_program.fellowship_guarunteed = True
            new_program.fellowship_description = request.form.get(f"fellowshipDescription"),
        else:
            new_program.fellowship_guarunteed = False

        db.session.add(new_program)
        db.session.commit()

        for item in request.form:
            if str(item).startswith("advisorRow"):
                num = str(item).split("-")[1]
                name = request.form.get(f"name-{num}")
                email = request.form.get(f"email-{num}")
                position = request.form.get(f"advisorType-{num}")

                if len(email) > 0:
                    found_contacts = True

                    new_contact = Contact(program_id=new_program.program_id, name=name, email=email, position=position, user_id=current_user.id)
                    db.session.add(new_contact)
                    db.session.commit()
        
        # Add contribution count
        current_user.contributions += 1
        db.session.commit()

    return render_template("new_program.html", user=current_user,
                           residency_opts=RESIDENCY_OPTIONS, prog_opts=PROGRAM_TYPES,
                           state_opts=STATES.keys())

@pages.route('/existing', methods=['GET', 'POST'])
@login_required
def existing():
    if request.method == 'POST':
        program_id = request.form.get('program_id')
        school = Program.query.filter_by(program_id=program_id).first()

        no_advisors_check = False
        if request.form.get('noAdvisorsCheck'):
            no_advisors_check = True
        found_advisors = False
        for item in request.form:
            if str(item).startswith("advisorRow"):
                num = str(item).split("-")[1]
                name = request.form.get(f"name-{num}")
                email = request.form.get(f"email-{num}")
                advisor_type = request.form.get(f"advisorType-{num}")

                if len(email) > 0:
                    found_advisors = True

                    new_advisor = Advisor(school_id=school_id, advisor_name=name, email=email, type=advisor_type, user_id=current_user.id)
                    db.session.add(new_advisor)
                    db.session.commit()
        
        if found_advisors or no_advisors_check:
            # Check Boxes
            if request.form.get('ccCheck'):
                school.community_college = True
            if request.form.get('hbcuCheck'):
                school.hbcu = True
            if request.form.get('msiCheck'):
                school.msi = True
            # Notes
            if len(request.form.get('notes')):
                school.notes = request.form.get('notes')

            school.completed = True
            school.user_id = current_user.id

            # Add contribution count
            current_user.contributions += 1

            db.session.commit()
        else:
            flash('You must either enter an advisor, or check that no advisors were found.', category='error')

    incomplete_programs = Program.query.filter_by(completed=False).all()
    if len(incomplete_programs) > 0:
        random_program = random.choice(incomplete_programs)
    else:
        random_program = None

    return render_template("existing.html", user=current_user, curr_program=random_program, residency_opts=RESIDENCY_OPTIONS, prog_opts=PROGRAM_TYPES)

@pages.route('/leaderboard', methods=['GET', 'POST'])
@login_required
def leaderboard():
    users_query = pd.read_sql("SELECT name,contributions,team FROM user", db.engine)
    top_users = users_query[users_query['contributions'] > 0]
    # Get total contributions
    total_contributions = sum(top_users['contributions'])

    # Pick top 20 users
    top_users = top_users.sort_values('contributions', ascending=False)[0:20]
    
    # Pick top 20 teams
    top_teams = users_query.groupby('team', as_index=False).sum(numeric_only=True)
    top_teams = top_teams[top_teams['team'].notna() & (top_teams['team'] != "")]
    top_teams = top_teams.sort_values('contributions', ascending=False).head(20)

    # Number of programs left
    incomplete_schools_count = len(Program.query.filter_by(completed=False).all())

    # Number of programs that we already have
    complete_schools_count = len(Program.query.filter_by(completed=True).all())
    current_advisors_count = len(Contact.query.all())

    return render_template("leaderboard.html", user=current_user, top_users=top_users, 
                           total_contributions=total_contributions, 
                           incomplete_schools_count=incomplete_schools_count, 
                           complete_schools_count=complete_schools_count,
                           current_advisors_count=current_advisors_count)

@pages.route('/merge', methods=['GET', 'POST'])
def merge_integration():
    programs = pd.read_csv("/Users/daniel/Documents/rirathon/import/programs.txt", sep="\t", encoding="cp1252")
    for idx, row in programs.iterrows():
        new_program = Program(program_id=row['program_id'], 
                              specialty=row['specialty'],
                              state=row['state'],
                              region=REGIONS[row['state']],
                              host_institution=row['host_institution'],
                              program_name=row['program_name'],
                              website=row['website'],
                              program_type=row['program_type'],
                              completed=False)
        db.session.add(new_program)

    contacts = pd.read_csv("/Users/daniel/Documents/rirathon/import/contacts.txt", sep="\t", encoding="cp1252")
    for idx, row in contacts.iterrows():
        new_contact = Contact(program_id=row['program_id'],
                              name=row['name'],
                              position=row['position'],
                              email=row['email'])
        db.session.add(new_contact)
    db.session.commit()

    return render_template("existing.html", user=current_user)