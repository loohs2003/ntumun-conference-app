import os

from cs50 import SQL
from flask import Flask, flash, redirect, render_template, request, session
from flask_session import Session
from werkzeug.security import check_password_hash
from datetime import datetime

from helpers import apology, login_required, admin_required

app = Flask(__name__)

# Configure session to use filesystem (instead of signed cookies)
app.config["SESSION_PERMANENT"] = False
app.config["SESSION_TYPE"] = "filesystem"
Session(app)

# Databases
db = SQL("sqlite:///ntumun.db")



@app.route("/", methods=["GET", "POST"])
def index():
    session.clear()
    return render_template("index.html")

@app.route("/login", methods=["GET", "POST"])
def login():

    session.clear()
    # If user sends his lOGIN details
    if request.method == "POST":

        # Do not accept Empty fields
        if not request.form.get("username") or not request.form.get("password"):
            return apology("no blanks",400)


        # Get his Information
        DELCODE = request.form.get("username")

        # Check if Delcode exist
        rows = db.execute("SELECT * FROM dels WHERE username = ?", DELCODE)
        if len(rows) != 1 or not check_password_hash(rows[0]["hash"],request.form.get("password")):
            return apology("Invalid username or password",403)


        # Remember user's session
        session["user_id"] = rows[0]["id"]

        return redirect("/homepage")

    else:
        return render_template("login.html")


@app.route("/homepage", methods=["GET", "POST"])
@login_required
def homepage():

    return render_template("homepage.html")


@app.route("/agenda", methods=["GET", "POST"])
@login_required
def agenda():
    if request.method == "GET":

        agenda = db.execute("SELECT* FROM agenda ORDER BY day, start_time")

        # Convert datetime format to DAY MONTH
        for agendarow in agenda:
            d = datetime.strptime(agendarow["day"], "%Y-%m-%d")
            agendarow["THEday"] = d.strftime("%a %d %B")



        return render_template("agenda.html", agenda = agenda )

@app.route("/agenda/row", methods=["GET", "POST"])
@login_required
def agendarow():
    if request.method == "GET":

        agenda = db.execute("SELECT* FROM agenda ORDER BY day, start_time")

        # Convert datetime format to DAY MONTH
        for agendarow in agenda:
            d = datetime.strptime(agendarow["day"], "%Y-%m-%d")
            agendarow["THEday"] = d.strftime("%a %d %B")



        return render_template("agendaJAVA.html", agenda = agenda )



@app.route("/logout")
def logout():
    """Log user out"""

    # Forget any user_id
    session.clear()

    # Redirect user to login form
    return redirect("/")



@app.route("/admin" , methods=["GET", "POST"])
@admin_required
def admin():
    """Log user out"""
    if request.method == "POST":
        agenda = db.execute("SELECT* FROM agenda ORDER BY day, start_time")
        action = request.form.get("action")
        announcements = db.execute("SELECT* FROM announcements ORDER BY created_at desc")
        for announcerow in announcements:
            d = datetime.strptime(announcerow["created_at"], "%Y-%m-%d %H:%M:%S")
            announcerow["THEday"] = d.strftime("%d %b, %I:%M %p")

        if action == "add":
            # Dont accept empty fields
            if not request.form.get("title") or not request.form.get("day") or not request.form.get("location") or not request.form.get("Start_time"):
                return redirect("/admin")
            try:
                datetime.strptime(request.form.get("day"), "%Y-%m-%d")
                datetime.strptime(request.form.get("Start_time"), "%H:%M")
            except ValueError:
                return apology("Please follow the format for day and time", 400)

            db.execute("INSERT INTO agenda (day,start_time,title,location) VALUES (?,?,?,?)", request.form.get("day"), request.form.get("Start_time"),request.form.get("title"),request.form.get("location"))
            #return render_template("admin.html", success = success , agenda = agenda)
            return redirect("/admin")

        if action == "Delete":
            # Cannot delete a blank
            if not request.form.get("titledel"):
                return redirect("/admin")

            idtoDELETE = request.form.get("titledel")
            db.execute("DELETE FROM agenda WHERE id = ?", idtoDELETE )
            # return render_template("admin.html", success = success, agenda = agenda )
            return redirect("/admin")

        if action == "AddAnnouce":
            if not request.form.get("ANNOtitle") or not request.form.get("ANNOmessage") or not request.form.get("importance"):
                return redirect("/admin")


            db.execute("INSERT INTO announcements (title,message,importance,target_role,target_council) VALUES (?,?,?,?,?)", request.form.get("ANNOtitle"), request.form.get("ANNOmessage"),request.form.get("importance"),request.form.get("target_role"),request.form.get("target_council"))
            #return render_template("admin.html", success = success , agenda = agenda)
            return redirect("/admin")

        if action == "DeleteANNO":
            if not request.form.get("announcementsDEL"):
                return redirect("/admin")

            idtoDELETO = request.form.get("announcementsDEL")
            db.execute("DELETE FROM announcements WHERE id = ?", idtoDELETO )
            # return render_template("admin.html", success = success, agenda = agenda )
            return redirect("/admin")













    else:
        agenda = db.execute("SELECT* FROM agenda ORDER BY day, start_time")

        announcements = db.execute("SELECT* FROM announcements ORDER BY created_at desc")
        for announcerow in announcements:
            d = datetime.strptime(announcerow["created_at"], "%Y-%m-%d %H:%M:%S")
            announcerow["THEday"] = d.strftime("%d %b, %I:%M %p")

        return render_template("admin.html",agenda = agenda, announcements = announcements)




@app.route("/announcements" , methods=["GET", "POST"])
@login_required
def announcements():

    if request.method == "POST":
        # what is the guy's role and council?
        HisCOUNCILis = (db.execute("SELECT council FROM dels WHERE id = ?", session["user_id"]))[0]["council"]
        HisROLEis = (db.execute("SELECT role FROM dels WHERE id = ?", session["user_id"]))[0]["role"]
        announcements = db.execute("SELECT* FROM announcements ORDER BY created_at desc")
        for announcerow in announcements:
            d = datetime.strptime(announcerow["created_at"], "%Y-%m-%d %H:%M:%S")
            announcerow["THEday"] = d.strftime("%d %b, %I:%M %p")

        return render_template("announcements.html",announcements = announcements)



    else:

        if session["user_id"] == 4:
            announcements = db.execute("SELECT* FROM announcements ORDER BY created_at desc")
            for announcerow in announcements:
                d = datetime.strptime(announcerow["created_at"], "%Y-%m-%d %H:%M:%S")
                announcerow["THEday"] = d.strftime("%d %b, %I:%M %p")
            return render_template("announcements.html",announcements = announcements)


        else:
            HisCOUNCILis = (db.execute("SELECT council FROM dels WHERE id = ?", session["user_id"]))[0]["council"]
            HisROLEis = (db.execute("SELECT role FROM dels WHERE id = ?", session["user_id"]))[0]["role"]
            announcements = db.execute("SELECT* FROM announcements WHERE (target_role = 'All' OR target_role = ?) AND (target_council = 'All' OR target_council = ?) ORDER BY created_at desc",HisROLEis, HisCOUNCILis )
            for announcerow in announcements:
                d = datetime.strptime(announcerow["created_at"], "%Y-%m-%d %H:%M:%S")
                announcerow["THEday"] = d.strftime("%d %b, %I:%M %p")
            return render_template("announcements.html",announcements = announcements)


@app.route("/announcements/cards")
@login_required
def announcement_cards():

        if session["user_id"] == 4:
            announcements = db.execute("SELECT* FROM announcements ORDER BY created_at desc")
            for announcerow in announcements:
                d = datetime.strptime(announcerow["created_at"], "%Y-%m-%d %H:%M:%S")
                announcerow["THEday"] = d.strftime("%d %b, %I:%M %p")
            return render_template("announcementsJAVASCRIPT.html",announcements = announcements)


        else:
            HisCOUNCILis = (db.execute("SELECT council FROM dels WHERE id = ?", session["user_id"]))[0]["council"]
            HisROLEis = (db.execute("SELECT role FROM dels WHERE id = ?", session["user_id"]))[0]["role"]
            announcements = db.execute("SELECT* FROM announcements WHERE (target_role = 'All' OR target_role = ?) AND (target_council = 'All' OR target_council = ?) ORDER BY created_at desc",HisROLEis, HisCOUNCILis )
            for announcerow in announcements:
                d = datetime.strptime(announcerow["created_at"], "%Y-%m-%d %H:%M:%S")
                announcerow["THEday"] = d.strftime("%d %b, %I:%M %p")
            return render_template("announcementsJAVASCRIPT.html",announcements = announcements)
