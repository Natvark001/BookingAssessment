#import classes from the models.py file, 
from models import db, HolidayIdeas,Location,HolidayDetails,CarCompany,Cars

#function used to load data into the database tables
def load_location():
    #this is the list of data as a dictionary
    location=[
    {
        "car_brand": "Volkswagen Polo",
        "seat_number": 5,
        "gear_box": "Manual",
        "price": 32,
        "company_id": 1,
        "location_id": 10,
        "car_image": "images/cars/vw-polo.jpg"
    },
    {
        "car_brand": "Ford Fiesta",
        "seat_number": 5,
        "gear_box": "Manual",
        "price": 30,
        "company_id": 2,
        "location_id": 7,
        "car_image": "images/cars/ford-fiesta.jpg"
    },
    {
        "car_brand": "Toyota Corolla",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 38,
        "company_id": 3,
        "location_id": 8,
        "car_image": "images/cars/toyota-corolla.jpg"
    },
    {
        "car_brand": "Honda Civic",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 40,
        "company_id": 4,
        "location_id": 1,
        "car_image": "images/cars/honda-civic.jpg"
    },
    {
        "car_brand": "Ford Focus",
        "seat_number": 5,
        "gear_box": "Manual",
        "price": 36,
        "company_id": 5,
        "location_id": 3,
        "car_image": "images/cars/ford-focus.jpg"
    },
    {
        "car_brand": "Volkswagen Golf",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 42,
        "company_id": 6,
        "location_id": 11,
        "car_image": "images/cars/vw-golf.jpg"
    },
    {
        "car_brand": "Nissan Qashqai",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 48,
        "company_id": 1,
        "location_id": 4,
        "car_image": "images/cars/nissan-qashqai.jpg"
    },
    {
        "car_brand": "Kia Sportage",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 50,
        "company_id": 2,
        "location_id": 9,
        "car_image": "images/cars/kia-sportage.jpg"
    },
    {
        "car_brand": "Toyota Camry",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 55,
        "company_id": 3,
        "location_id": 10,
        "car_image": "images/cars/toyota-camry.jpg"
    },
    {
        "car_brand": "Toyota RAV4",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 58,
        "company_id": 4,
        "location_id": 7,
        "car_image": "images/cars/toyota-rav4.jpg"
    },
    {
        "car_brand": "Honda CR-V",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 60,
        "company_id": 5,
        "location_id": 8,
        "car_image": "images/cars/honda-crv.jpg"
    },
    {
        "car_brand": "Tesla Model 3",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 70,
        "company_id": 6,
        "location_id": 1,
        "car_image": "images/cars/tesla-model-3.jpg"
    },
    {
        "car_brand": "Audi A4",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 75,
        "company_id": 1,
        "location_id": 3,
        "car_image": "images/cars/audi-a4.jpg"
    },
    {
        "car_brand": "BMW 3 Series",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 78,
        "company_id": 2,
        "location_id": 11,
        "car_image": "images/cars/bmw-3.jpg"
    },
    {
        "car_brand": "Mercedes-Benz C-Class",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 82,
        "company_id": 3,
        "location_id": 4,
        "car_image": "images/cars/mercedes-c.jpg"
    },
    {
        "car_brand": "Audi Q5",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 90,
        "company_id": 4,
        "location_id": 9,
        "car_image": "images/cars/audi-q5.jpg"
    },
    {
        "car_brand": "Range Rover Evoque",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 95,
        "company_id": 5,
        "location_id": 10,
        "car_image": "images/cars/evoque.jpg"
    },
    {
        "car_brand": "Toyota Land Cruiser Prado",
        "seat_number": 7,
        "gear_box": "Automatic",
        "price": 100,
        "company_id": 6,
        "location_id": 7,
        "car_image": "images/cars/toyota-prado.jpg"
    },
    {
        "car_brand": "Mercedes-Benz E-Class",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 110,
        "company_id": 1,
        "location_id": 8,
        "car_image": "images/cars/mercedes-e.jpg"
    },
    {
        "car_brand": "BMW X5",
        "seat_number": 5,
        "gear_box": "Automatic",
        "price": 120,
        "company_id": 2,
        "location_id": 1,
        "car_image": "images/cars/bmw-x5.jpg"
    }


    ]
    # for places in location:
    #     loc=Cars(**places)
    #     db.session.add(loc)
    #     db.session.flush()
        
    # db.session.commit()
    # print('Successful')



    


  

    

   



