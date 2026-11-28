from datetime import datetime
from flask_sqlalchemy import SQLAlchemy
import sqlite3
db=SQLAlchemy()

class Location(db.Model):
    location_id=db.Column(db.Integer,primary_key=True)
    location=db.Column(db.String(100),nullable=False)
    #relationshipmapping below:
    loc=db.relationship('HolidayIdeas',back_populates='hol',cascade='all, delete-orphan')




class HolidayIdeas(db.Model):
    holiday_id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100),nullable=False)
    holiday_type=db.Column(db.String(50),nullable=False)
    image=db.Column(db.String,nullable=False)
    location_id=db.Column(db.Integer(),db.ForeignKey('location.location_id'),nullable=False)
    #relationshipmapping below:
    hol=db.relationship('Location', back_populates='loc')


