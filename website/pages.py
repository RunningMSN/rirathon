from flask import Blueprint, render_template, request, flash, jsonify
from flask_login import login_required, current_user
from . import db
from .models import Program, Contact, User
from .settings import RESIDENCY_OPTIONS, REGIONS, PROGRAM_TYPES, STATES, STATES_INVERSE
import json
import random
import pandas as pd

pages = Blueprint('pages', __name__)


@pages.route('/new_program', methods=['GET', 'POST'])
@login_required
def new_program():
    if request.method == 'POST':
        
        new_program = Program(user_id =current_user.id,
                              specialty=request.form.get(f"specialty"),
                              state=STATES[request.form.get(f"state")],
                              region=REGIONS[STATES[request.form.get(f"state")]],
                              host_institution=request.form.get(f"host_inst"),
                              program_name=request.form.get(f"prog_name"),
                              website=request.form.get(f"website"),
                              protected_time=request.form.get(f"protectedTime"),
                              notes=request.form.get(f"notes"),
                              completed=True
                              )

        # Program types
        if request.form.get('pstpCheck'):
             new_program.prog_pstp = True
        if request.form.get('starrCheck'):
             new_program.prog_starr = True
        if request.form.get('catCheck'):
             new_program.prog_cat = True
        if request.form.get('fellowshipCheck'):
            new_program.prog_fellowship = True
        if request.form.get('progOtherCheck'):
             new_program.prog_other = request.form.get(f"progOther")

        # Add other specialties
        if request.form.get(f"specialty") == "Other":
                    new_program.program_type = request.form.get(f"specialtyOther")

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

@pages.route('/', methods=['GET', 'POST'])
@login_required
def existing():
    if request.method == 'POST':
        program_id = request.form.get('program_id')
        program = Program.query.filter_by(program_id=program_id).first()
        program.user_id =current_user.id
        program.specialty=request.form.get(f"specialty")
        program.state=STATES[request.form.get(f"state")]
        program.region=REGIONS[STATES[request.form.get(f"state")]]
        program.host_institution=request.form.get(f"host_inst")
        program.program_name=request.form.get(f"prog_name")
        program.website=request.form.get(f"website")
        program.program_type=request.form.get(f"residency_type")
        program.protected_time=request.form.get(f"protectedTime")
        program.notes=request.form.get(f"notes")
        program.completed=True
        program.review_flag=False

         # Program types
        if request.form.get('pstpCheck'):
            program.prog_pstp = True
        if request.form.get('starrCheck'):
            program.prog_starr = True
        if request.form.get('catCheck'):
            program.prog_cat = True
        if request.form.get('fellowshipCheck'):
            program.prog_fellowship = True
        if request.form.get('progOtherCheck'):
            program.prog_other = request.form.get(f"progOther")
        # Other specialty
        if request.form.get(f"specialty") == "Other":
                    program.specialty = request.form.get(f"specialtyOther")

        if request.form.get('fellowCheck'):
            program.fellowship_guarunteed = True
            program.fellowship_description = request.form.get(f"fellowshipDescription"),
        else:
            program.fellowship_guarunteed = False

        if request.form.get('reviewFlag'):
             program.review_flag = True

        db.session.commit()
        
        for item in request.form:
            if str(item).startswith("advisorRow"):
                num = str(item).split("-")[1]
                name = request.form.get(f"name-{num}")
                email = request.form.get(f"email-{num}")
                position = request.form.get(f"advisorType-{num}")
                existing_id = request.form.get(f"contactId-{num}")

                if len(email) > 0:
                    if existing_id:
                        contact_lookup = Contact.query.filter_by(contact_id=existing_id).first()
                        contact_lookup.name=name
                        contact_lookup.email=email
                        contact_lookup.position=position
                    else:
                        new_contact = Contact(program_id=program.program_id, name=name, email=email, position=position, user_id=current_user.id)
                        db.session.add(new_contact)

        # Add contribution count
        current_user.contributions += 1
        db.session.commit()
                

    incomplete_programs = Program.query.filter_by(completed=False).all()
    if len(incomplete_programs) > 0:
        random_program = random.choice(incomplete_programs)
        contacts = Contact.query.filter_by(program_id=random_program.program_id).all()

        if len(contacts) == 0:
                contacts = [Contact(program_id = random_program.program_id)]
    else:
        random_program = None
        contacts = []

    return render_template("existing.html", user=current_user, curr_program=random_program,
                           residency_opts=RESIDENCY_OPTIONS, prog_opts=PROGRAM_TYPES,
                           state_opts=STATES.keys(), states_inverse=STATES_INVERSE, contacts=contacts)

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

@pages.route('/programs', methods=['GET', 'POST'])
@login_required
def programs():
    programs=Program.query.order_by(-Program.completed, Program.host_institution).all()

    return render_template("programs.html", user=current_user, programs=programs)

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
                              completed=False)
        if row['program_pstp'] == 1:
             new_program.prog_pstp = True
        if row['program_starr'] == 1:
             new_program.prog_starr = True
        if row['program_research_categorical'] == 1:
             new_program.prog_cat = True
        if row['program_fellowship'] == 1:
            new_program.prog_fellowship = True
        print(new_program)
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