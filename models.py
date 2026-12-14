#import all libraries and functions
from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import JSON
import sqlite3

db=SQLAlchemy() #instantiating SQLalchemy


#creating table Locations in the database
class Location(db.Model):
    location_id=db.Column(db.Integer(),primary_key=True)
    location=db.Column(db.String(100),nullable=False)
    #relationshipmapping below:
    loc=db.relationship('HolidayIdeas',back_populates='hol',cascade='all, delete-orphan')

#creating table Holiday Ideas in the database
class HolidayIdeas(db.Model):
    holiday_id=db.Column(db.Integer(),primary_key=True)
    name=db.Column(db.String(50),nullable=False)
    location=db.Column(db.String(100),nullable=False)
    holiday_type=db.Column(db.String(50),nullable=False)
    image1=db.Column(db.String(200),nullable=False)
    image2=db.Column(db.String(200),nullable=False)
    location_id=db.Column(db.Integer(),db.ForeignKey('location.location_id'),nullable=False)
    #relationshipmapping below:
    hol=db.relationship('Location', back_populates='loc')
    ideadets=db.relationship('HolidayDetails',back_populates='holdeets',cascade='all, delete-orphan')
    holbook=db.relationship('Bookings',back_populates='bookhols')
   
#creating table Holiday Details, that saves details for each holiday idea in the database
class HolidayDetails(db.Model):
    details_id=db.Column(db.Integer(),primary_key=True)
    about=db.Column(db.String(200),nullable=False)
    time_to_travel=db.Column(db.String(50),nullable=False)
    stay=db.Column(db.String(200),nullable=False)
    direction=db.Column(db.String(200),nullable=False)
    price=db.Column(db.Integer(),nullable=False)
    holiday_id=db.Column(db.Integer(),db.ForeignKey('holiday_ideas.holiday_id'),nullable=False)
    todo=db.Column(JSON,nullable=False)
    #relationship mapping
    holdeets=db.relationship('HolidayIdeas',back_populates='ideadets')

#creating table Company for each car in the database.
class CarCompany(db.Model):
    company_id=db.Column(db.Integer(),primary_key=True)
    company_name=db.Column(db.String(50),nullable=False)
    brief=db.Column(db.String(100), nullable=False)   
    #relationship mapping
    compcar=db.relationship('Cars',back_populates='cardeets',cascade='all, delete-orphan')

#creating table Cars in the database
class Cars(db.Model):
    car_id=db.Column(db.Integer(),primary_key=True)
    car_brand=db.Column(db.String(50),nullable=False)
    seat_number=db.Column(db.Integer(),nullable=True)
    gear_box=db.Column(db.String(50),nullable=False)
    price=db.Column(db.Integer(),nullable=False)
    car_image=db.Column(db.String(200),nullable=False)
    company_id=db.Column(db.Integer(),db.ForeignKey('car_company.company_id'), nullable=False)
    location_id=db.Column(db.Integer(),db.ForeignKey('location.location_id'),nullable=False)
    #relationship mapping
    cardeets=db.relationship('CarCompany',back_populates='compcar')
    carbook=db.relationship('Bookings',back_populates='bookdeets')

#creating table bookings in the database
class Bookings(db.Model):
    booking_id=db.Column(db.Integer(),primary_key=True)
    booking_ref=db.Column(db.String(50),nullable=True)
    booking_type=db.Column(db.String(50),nullable=False)
    booking_date=db.Column(db.DateTime(),default=datetime.utcnow)
    holiday_id=db.Column(db.Integer(),db.ForeignKey('holiday_ideas.holiday_id'),nullable=True)
    car_id=db.Column(db.Integer(),db.ForeignKey('cars.car_id'),nullable=True)
    #relationship mapping
    bookdeets=db.relationship('Cars',back_populates='carbook')
    bookhols=db.relationship('HolidayIdeas',back_populates='holbook')


