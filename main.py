import os

from flask import Flask, render_template,request,jsonify
from flask_migrate import Migrate
from models import db, Location,HolidayIdeas


app=Flask(__name__)

# helps to locate database path
project_folder=os.path.abspath(os.path.dirname(__file__))
database_file=os.path.join(project_folder, "database.db")

app.config["SQLALCHEMY_DATABASE_URI"]=f"sqlite:///{database_file}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db.init_app(app)
migrate=Migrate(app,db)

# Creates any missing tables
with app.app_context():
    db.create_all()

@app.route('/')
def home_page():
    return render_template('index.html')

@app.route('/getaway/holiday')
def holiday():
    location = request.args.get("id")
    return render_template('holiday.html',location=location)

@app.route('/getaway/bookings')
def bookings():
    return render_template('bookings.html')







if __name__=='__main__':
    app.run(debug=True,port=7070)