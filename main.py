# Name: Nathaniel Oshoba
# StudentID: W26023115

#import libraries and functions to be used
from datetime import datetime
import os
from datetime import date
import random
from flask import Flask, render_template,request,jsonify,flash,redirect,url_for
from flask_migrate import Migrate

#local imports below
from models import db, Location,HolidayIdeas,HolidayDetails,CarCompany,Cars,Bookings
from data import load_location

app=Flask(__name__)

# helps to locate database path
project_folder=os.path.abspath(os.path.dirname(__file__))
database_file=os.path.join(project_folder, "database.db")

app.config['SECRET_KEY']='yuerQwSDR1230mnhpoouu&qre34xorXP?/p2' #secret key is set to enable flash work on the app
app.config["SQLALCHEMY_DATABASE_URI"]=f"sqlite:///{database_file}" #here the database URL is configured to the path
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False #helps to track modifications

db.init_app(app)
migrate=Migrate(app,db)

# Creates any missing tables
with app.app_context():
    db.create_all()
    load_location()

#creates route for the home page
@app.route('/')
def home_page():
    random_number=random.sample(range(1,45),12)
    holiday=db.session.query(HolidayIdeas).filter(HolidayIdeas.holiday_id.in_(random_number)).limit(8).all()
    return render_template('index.html',holiday=holiday)

#creates route for the each holiday page
@app.route('/getaway/holiday/<name>')
def holiday(name):
    location = db.session.query(HolidayIdeas).filter(HolidayIdeas.name==name).first()
    details=db.session.query(HolidayDetails).filter(HolidayDetails.holiday_id==location.holiday_id).first()
    return render_template('holiday.html',location=location,details=details)

#creates route for the booking page
@app.route('/getaway/bookings')
def bookings():
    holidays=db.session.query(Bookings).filter(Bookings.booking_type=='holiday').all()
    cars=db.session.query(Bookings).filter(Bookings.booking_type=='car').all()
    return render_template('bookings.html',holidays=holidays,cars=cars)

#creates route for the search results of destinations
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
        flash("Invalid request method",category='danger')
        return redirect(url_for('home_page'))

##creates route for the holiday details page
@app.route('/getaway/holidaydetails/<name>/<startdate>/<enddate>/<adults>')
def holiday_details(name,startdate,enddate,adults):
    start = datetime.strptime(startdate, "%Y-%m-%d")
    end = datetime.strptime(enddate, "%Y-%m-%d")
    days = (end - start).days
    location = db.session.query(HolidayIdeas).filter(HolidayIdeas.name==name).first()
    return render_template('holidaydetails.html',location=location,startdate=startdate,days=days,adults=adults)

#helps the back button return to the previous page
@app.route('/getaway/result/<location_id>')
def back(location_id):
    results=db.session.query(HolidayIdeas).filter(HolidayIdeas.location_id==location_id).all()
    destination=db.session.query(Location).filter(Location.location_id==location_id).first()
    return render_template('results.html',results=results,destination=destination.location)

#creates route for the car rentals
@app.route("/getaway/carrentals")
def car_rentals():
    company=db.session.query(CarCompany).all()
    return render_template('car-rentals.html',company=company)

#this route returns list of cars
@app.route('/getaway/cars',methods=['post','get'])
def cars():
    if request.method=="POST":
        location=request.form.get('location').title()
        destination=db.session.query(Location).filter(Location.location==location).first()
        if destination is None:
            flash("Location not Available")
            return redirect(url_for('car_rentals'))
        cars=db.session.query(Cars).filter(Cars.location_id==destination.location_id).all()
        return render_template('cars.html',cars=cars)

#this routes helps to return the search result for cars
@app.route('/getaway/cars/<location_id>')
def back_cars(location_id):
    cars=db.session.query(Cars).filter(Cars.location_id==location_id).all()
    return render_template('cars.html',cars=cars)

#this route returns details of each car
@app.route("/getaway/cardetails/<name>")
def car_details(name):
    car_deet=db.session.query(Cars).filter(Cars.car_brand==name).first()
    return render_template('car.html',car_deet=car_deet)

#creates payment route
@app.route("/getaway/pay/<booking>/<bookid>")
def pay(booking,bookid):
    return render_template('payment.html',id=bookid, booking=booking)

#creates payment successful route
@app.route("/success",methods=['post','get'])
def success():
    if request.method=='POST':
        booking_type=request.form.get('booking_type')
        holiday_id=request.form.get('holiday_id')
        car_id=request.form.get('car_id')
        if booking_type == 'holiday':
            booking=Bookings(booking_type=booking_type,holiday_id=holiday_id)
        elif booking_type == 'car':
            booking=Bookings(booking_type=booking_type,car_id=car_id)
        db.session.add(booking)
        db.session.flush()
        ref=f"{booking.booking_id:04d}"
        booking.booking_ref = ref
        db.session.commit()
        return render_template('paymentsucess.html')
    else:
        flash("Invalid Request Method")
        return redirect(url_for('home_page'))


if __name__=='__main__':
    app.run(debug=True,port=7070)