from pydantic import BaseModel
from sqlmodel import SQLModel, Field, Relationship
from datetime import date, time


class Address(SQLModel, table = True):
    id : int | None = Field(default  = None, primary_key = True)
    city : str | None = Field(default = None)
    state : str  | None = Field(default  = None)
    country : str | None =  Field(default = None)
    pincode : int | None = Field(default = None)
    latitude : float | None = Field(default  = None)
    longitude   : float | None = Field(default = None)
    

class Bank(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    name: str | None = Field(default=None)
    address_id: int | None = Field(default=None, foreign_key="address.id")
    address: Address | None = Relationship() 
    email: str = Field(index=True, unique=True)
    phone: int | None = Field(default=None)
    type: str | None = Field(default=None)


class Customer(SQLModel, table = True):
    id : int | None = Field(default = None, primary_key = True)
    first_name : str | None = Field(default = None)
    last_name  : str | None = Field(default = None)
    email : str = Field(index = True, unique = True)
    gender : str | None = Field(default = None)
    age : int | None = Field(default = None)
    address_id: int | None = Field(default=None, foreign_key="address.id")
    address: Address | None = Relationship() 
    adhaar_number : int | None = Field(default = None)
    pan_number : int | None = Field(default = None)
    registration_date : date | None = Field(default = None)
    is_atm: bool | None = Field(default = None)


class Card(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    card_number: str = Field(unique=True)
    card_type: str | None = Field(default=None)
    cvv: str | None = Field(default = None)
    expiry_date: date | None = Field(default = None)
    status: str | None = Field(default="active")
    pin: str | None = Field(default=None)


class Atm(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    customer_id: int = Field(default=None, foreign_key="customer.id")
    customer: Customer | None = Relationship()
    card_id: int | None = Field(default=None, foreign_key="card.id")
    card: Card | None = Relationship()
    amount: int | None = Field(default=None)
    transaction_id: int | None = Field(default=None, foreign_key="transaction.id")
    transaction: Transaction | None = Relationship()


class Account(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    customer_id: int | None = Field(default=None, foreign_key="customer.id")
    customer: Customer | None = Relationship()  
    type: str | None = Field(default=None)
    balance: int | None = Field(default=None)
    opening_date: date | None = Field(default=None)
    status: str | None = Field(default=None)
    branch_id: int | None = Field(default=None)
    interest_rate: int | None = Field(default=None)
    number: str = Field(unique=True)
    ifsc_code: int | None = Field(default=None)


class Branch(SQLModel, table = True):
    id : int | None = Field(default = None, primary_key = True)
    name : str  | None = Field(default = None)
    address_id: int | None = Field(default=None, foreign_key="address.id")
    address : Address | None = Relationship()
    email : str  =  Field(index = True, unique = True)
    phone : str | None = Field(default = None)


class Employee(SQLModel, table  = True):
     id : int | None = Field(default = None, primary_key = True)
     first_name : str | None = Field(default = None)
     last_name  : str | None = Field(default = None)
     email : str = Field(index = True, unique  = True)
     gender : str | None = Field(default = None)
     age : int | None = Field(default = None)
     address_id: int | None = Field(default=None, foreign_key="address.id")
     address : Address | None = Relationship()
     salary : float | None = Field(default = None)
     designation : str | None = Field(default = None)
     joining_date : date | None = Field(default = None)


class Transfer(SQLModel, table  = True):
     id : int | None = Field(default = None, primary_key = True)
     account_id: int | None = Field(default=None, foreign_key="account.id") 
     account: Account | None = Relationship()
     customer_id : int  = Field(default = None, foreign_key = "customer.id")
     customer : Customer | None = Relationship()
     amount: int | None = Field(default=None)



class Transaction(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    account_id: int | None = Field(default=None, foreign_key="account.id") 
    account: Account | None = Relationship()
    refrence_no: str | None = Field(default=None)
    type: str | None = Field(default=None)
    payment_date: date | None = Field(default=None)
    payment_time: time | None = Field(default=None)
    amount: int | None = Field(default=None)


class Loan(SQLModel, table = True):
    id : int | None = Field(default = None, primary_key = True)
    customer_id : int  = Field(default = None, foreign_key = "customer.id")
    customer : Customer | None = Relationship()
    type : str | None = Field(default  = None)
    amount :  int  | None = Field(default  = None)
    start_date : date | None = Field(default = None)
    end_date : date | None = Field(default  = None)
    interst_rate : int | None  = Field(default  = None)
    status : str | None = Field(default  = None)


class Beneficiary(SQLModel, table  = True):
    id : int | None = Field(default = None, primary_key  = True)
    name : str | None = Field(default = None)
    bank_id : int  | None = Field(default = None, foreign_key = "bank.id")
    bank : Bank | None = Relationship()
    customer_id : int  = Field(default = None, foreign_key = "customer.id")
    customer : Customer | None = Relationship()


class Fixed_Deposit(SQLModel, table  = True):
     id : int | None = Field(default = None, primary_key  = True)
     customer_id : int  = Field(default = None, foreign_key = "customer.id")
     customer : Customer | None = Relationship()
     account_id : int | None = Field(default = None, foreign_key = "account.id")
     account : Account | None = Relationship()
     interst_rate : int | None  = Field(default = None)
     amount : int  | None = Field(default = None)
     start_date : date | None  = Field(default = None)
     end_date : date  | None = Field(default = None)
     status : str | None = Field(default = None)

class Nominee(SQLModel, table = True):
    id : int | None = Field(default = None, primary_key = True)
    name : str | None  = Field(default = None)
    account_id : int | None = Field(default = None, foreign_key = "account.id")
    account : Account | None = Relationship()
    customer_id : int  = Field(default = None, foreign_key = "customer.id")
    customer : Customer | None = Relationship()
    phone : str | None  = Field(default = None)
    relation : str | None = Field(default = None)


class Netbanking(SQLModel, table  = True):
    id : int | None = Field(default = None, primary_key = True)
    name : str | None  = Field(default = None)
    account_id : int | None = Field(default = None, foreign_key = "account.id")
    account : Account | None = Relationship()
    customer_id : int  = Field(default = None, foreign_key = "customer.id")
    customer : Customer | None = Relationship()
    type : str | None = Field(default = None)

class Withdrawal(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    amount: int | None = Field(default=None)
    type: str | None = Field(default=None)
    atm_id: int | None = Field(default=None, foreign_key="atm.id")
    atm: Atm | None = Relationship()
    bank_id: int | None = Field(default=None, foreign_key="bank.id")
    bank: Bank | None = Relationship()

