from fastapi import Fastapi

app=Fastapi()
@app.get('/health')
def health():
    return {"app" :"app is running"}

import enum
class UserRole(str,enum.Enum):
    tenant="tenant"
    owner="owner"
    admin="admin"
from pydantic import Basemodel,EmailStr,Filed,field_validator,model_validator,ConfigDict
from datetime import datetime
from decimal import Decimal
class RegisterIn(Basemodel):
    name:str=Filed(min_lenght=2,max_lenght=120)
    email:EmailStr
    password:str=Filed(min_lenght=8, max_lenght=128)
    role:UserRole=UserRole.tenant
    @field_validator('name')
    @classmethod
    def validate_name(cls,value:str):
        value=value.replace(' ','')
        if value== "":
            raise ValueError('Name cannot be empty')
        if not all(ch.isalpha() or ch == ' ' for ch in value):
            raise ValueError('name must contain aphabets and spaces only')
        return value
class BookingStatus(str,enum.Enum):
    pending="pending"
    approved="approved"
    cancelled="cancelled"
    rejected="rejected"

class Authentication(Basemodel):
    name:str=Filed(min_lenght=1,max_lenght=120)
    email:EmailStr=Filed()
    password:str=Filed(min_lenght=8,max_lenght=128)
    role:UserRole=Filed(default=UserRole.tenant) 
class LoginIN(Basemodel):
    email:EmailStr=Filed()
    password:str=Filed()
class UserOut(Basemodel):
    model_config= ConfigDict(from_attributes=True)
    id:int
    name:str
    email:EmailStr
    role:UserRole
    is_active:bool
class TokenOut(Basemodel):
    access_token:str=Filed()
    token_type:str=Filed(default="bearer")
    user:UserOut=Filed()
    
class PropertyCreate(Basemodel):
    title:str=Filed(min_lenght=2,max_lenght=180)
    description:str=Filed(min_lenght=1,max_lenght=10000) 
    location:str=Filed(min_lenght=1,max_lenght=255)
    price_per_month=Decimal=Filed(gt=0,max_digits=10,decimal_places=2) 
    bedrooms:int=Filed(min_length=0,max_length=100)
class PropertyUpdate(Basemodel):
    title:str | None =Filed(default=None,min_lenght=2,max_lenght=180)
    description: str| None =Filed(min_lenght=1,max_lenght=10000)
    location:str| None =Filed(min_lenght=2,max_lenght=255)
    price_per_month:Decimal |None =Filed(gt=0,max_digit=10,max_decimal_places=2)
    bedrooms:int |None =Filed(default=None,min_lenght=0,max_lenght=100)
    is_available:bool|None=None
class PropertyOut(Basemodel):
    model_config= ConfigDict(from_attributes=True)
    id:int=Filed()
    owner_id:int=Filed()
    title:str=Filed()
    description:str=Filed()
    location:str=Filed()
    price_per_month=Decimal=Filed()
    bedrooms:int=Filed()
    image_path:str|None
    is_available=bool=Filed()
class BookingCreate(Basemodel):
    start_date:datetime
    end_date:datetime
    @model_validator(mode='after')
    def validate_dates(self):
        if self.start_date>=self.end_date:
            raise ValueError("end date must be grrater thab the start date")
        return self

     
class BookingOut(Basemodel):
    id:int
    tenant_id:int
    property_id:int
    start_date:datetime
    end_date:datetime
    status:bool
    requested_at:bool
