
from fastapi import FastAPI
from mongoengine import *



class User(Document):
    name=StringField()
    address=StringField()
    phone=IntField(unique=True,)
    age=IntField()


    def payload(self):
        return {
            "ID":str(self.id),
            "Name":self.name,
            "Phone":self.phone,
            "Age":self.age,
            "Address":self.address
        }
 

