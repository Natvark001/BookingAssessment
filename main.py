import os
import random
from flask import Flask, render_template,request,jsonify,flash,redirect,url_for
from flask_migrate import Migrate
from models import db, Location,HolidayIdeas,HolidayDetails
from data import load_location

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
    load_location()

@app.route('/')
def home_page():
    random_number=random.sample(range(1,45),12)
    holiday=db.session.query(HolidayIdeas).filter(HolidayIdeas.holiday_id.in_(random_number)).limit(8).all()
    return render_template('index.html',holiday=holiday)

@app.route('/getaway/holiday/<name>')
def holiday(name):
    location = db.session.query(HolidayIdeas).filter(HolidayIdeas.name==name).first()
    details=db.session.query(HolidayDetails).filter(HolidayDetails.holiday_id==location.holiday_id).first()
    return render_template('holiday.html',location=location,details=details)

@app.route('/getaway/bookings')
def bookings():
    return render_template('bookings.html')

@app.route('/getaway/result',methods=['post','get'])
def results():
    
    if request.method=='POST':
        destination=request.form.get('destination').title()
        startdate=request.form.get('startdate')
        enddate=request.form.get('enddate')
        adults=request.form.get('adults')
        child=request.form.get('children')

        dest=db.session.query(Location).filter(Location.location==destination).first()
        if dest is None:
            flash("Destination not found",category='danger')
            return redirect(url_for('home_page'))
        results=db.session.query(HolidayIdeas).filter(HolidayIdeas.location_id==dest.location_id).all()
        return render_template('results.html',results=results,startdate=startdate,enddate=enddate,adults=adults,child=child, destination=destination)
    else:
        return redirect(url_for('results'))

@app.route('/getaway/holidaydetails/<name>')
def holiday_details(name):
    location = db.session.query(HolidayIdeas).filter(HolidayIdeas.name==name).first()
    return render_template('holidaydetails.html',location=location)





if __name__=='__main__':
    app.run(debug=True,port=7070)