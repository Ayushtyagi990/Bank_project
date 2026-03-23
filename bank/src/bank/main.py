from fastapi import FastAPI, Depends,HTTPException
from sqlmodel import Session, select
from sqlalchemy.orm import selectinload
from .model import Address, Bank, Customer, Account, Transaction, Loan, Branch, Employee, Card, Atm, Beneficiary, Fixed_Deposit, Nominee, Netbanking, Withdrawal, Transfer
from .database import get_session

app = FastAPI()

@app.post("/address")
def create_Address(Address : Address, session : Session = Depends(get_session)):
    session.add(Address)
    session.commit()
    session.refresh(Address)
    return Address

@app.get("/address")
def get_address(session : Session = Depends(get_session)):
    address = session.exec(select(Address)).all()
    return address
@app.get("/address{address_id}")
def get_address(address_id: int, session : Session = Depends(get_session)):
    address = session.get(Address,address_id)
    return address
@app.delete("/address",status_code = 204)
def delete_address(session : Session = Depends(get_session)):
    address = session.exec(select(Address)).all()
    if not address:
        raise HTTPException(status_code = 404, detalis = "address not found")
    session.delete(address)
    session.commit()
    return {"details" : "address not found"}

@app.post("/Bank/")
def create_Bank(Bank : Bank, session : Session = Depends(get_session)):
    session.add(Bank)
    session.commit()
    session.refresh(Bank)
    return Bank
@app.get("/bank")
def get_bank(session : Session = Depends(get_session)):
    bank = session.exec(select(Bank)).all()
    return bank


@app.post("/Customer/")
def create_Customer(Customer : Customer, session : Session = Depends(get_session)):
    session.add(Customer)
    session.commit()
    session.refresh(Customer)
    return Customer


@app.post("/Account/")
def create_Account(Account : Account, session : Session = Depends(get_session)):
    session.add(Account)
    session.commit()
    session.refresh(Account)
    return Account


@app.get("/get-account")
def read_acounts(session: Session = Depends(get_session)):
    accounts = session.exec(
    select(Account).options(selectinload(Account.customer)).where(Account.customer_id == 1)
    ).all()
    result = []
    for acc in accounts:
        acc_data = acc.dict()
        print(acc_data)
        if acc.address:
            acc_data["customer"] = acc.customer.dict()
        result.append(acc_data)

    return result




@app.post("/Transaction/")
def create_Transaction(Transaction : Transaction, session : Session = Depends(get_session)):
    session.add(Transaction)
    session.commit()
    session.refresh(Transaction)
    return Transaction

@app.get("/get-transaction")
def read_transactions(session: Session = Depends(get_session)):
    transactions = session.exec(
    select(Transaction).options(selectinload(Transaction.account)).where(Transaction.account_id == 1)
    ).all()
    result = []
    for  tra in transactions:
        tra_data = tra.dict()
        print(tra_data)
        if tra.address:
            tra_data["account"] = tra.account.dict()
        result.append(tra_data)

    return result



@app.post("/Loan/")
def create_Loan(Loan : Loan, session : Session = Depends(get_session)):
    session.add(Loan)
    session.commit()
    session.refresh(Loan)
    return Loan

@app.get("/get-Loan")
def read_Loans(session: Session = Depends(get_session)):
    Loans = session.exec(
    select(Loan).options(selectinload(Loan.customer)).where(Loan.customer_id == 1)
    ).all()
    result = []
    for lon in Loans:
        lon_data = lon.dict()
        print(lon_data)
        if lon.address:
            lon_data["customer"] = lon.customer.dict()
        result.append(lon_data)

    return result


@app.post("/Branch/")
def create_Branch(Branch : Branch, session : Session = Depends(get_session)):
    session.add(Branch)
    session.commit()
    session.refresh(Branch)
    return Branch

@app.get("/get-Branch")
def read_Branchs(session: Session = Depends(get_session)):
    Branchs = session.exec(
    select(Branch).options(selectinload(Branch.address)).where(Branch.address_id == 1)
    ).all()
    result = []
    for bran in Branchs:
        bran_data = bran.dict()
        print(bran_data)
        if bran.address:
            bran_data["address"] = bran.address.dict()
        result.append(bran_data)

    return result


@app.post("/Employee/")
def create_Employee(Employee : Employee, session : Session = Depends(get_session)):
    session.add(Employee)
    session.commit()
    session.refresh(Employee)
    return Employee

@app.post("/Card/")
def create_Card(Card : Card, session : Session = Depends(get_session)):
    session.add(Card)
    session.commit()
    session.refresh(Card)
    return Card
@app.get("/get-card")
def read_cards(session: Session = Depends(get_session)):
    cards = session.exec(
    select(Card).options(selectinload(Card.account)).where(Card.account_id == 1)
    ).all()
    result = []
    for car in cards:
        car_data = car.dict()
        print(car_data)
        if car.account:
            car_data["account"] = car.account.dict()
        result.append(car_data)

    return result


@app.post("/Atm/")
def create_Atm(Atm : Atm, session : Session = Depends(get_session)):
    session.add(Atm)
    session.commit()
    session.refresh(Atm)
    return Atm
@app.get("/get-atm")
def read_atms(session: Session = Depends(get_session)):
    atms = session.exec(
    select(Atm).options(selectinload(Atm.customer)).where(  Atm.customer_id == 1)
    ).all()
    result = []
    for at in atms:
        at_data = at.dict()
        print(at_data)
        if at.customer:
            at_data["customer"] = at.customer.dict()
        result.append(at_data)

    return result

@app.post("/Beneficiary/")
def create_Beneficiary(Beneficiary : Beneficiary, session : Session = Depends(get_session)):
    session.add(Beneficiary)
    session.commit()
    session.refresh(Beneficiary)
    return Beneficiary

@app.get("/get-beneficiary")
def read_beneficiarys(session: Session = Depends(get_session)):
    Beneficiarys = session.exec(
    select(Beneficiary).options(selectinload(Beneficiary.customer)).where(Beneficiary.customer_id == 1)
    ).all()
    result = []
    for bane in Beneficiarys:
        bane_data = bane.dict()
        print(bane_data)
        if bane.customer:
            bane_data["customer"] = bane.customer.dict()
        result.append(bane_data)

    return result


@app.post("/Fixed_Deposit/")
def create_Fixed_Deposit(Fixed_Deposit :Fixed_Deposit, session : Session = Depends(get_session)):
    session.add(Fixed_Deposit)
    session.commit()
    session.refresh(Fixed_Deposit)
    return Fixed_Deposit

@app.get("/get-Deposit")
def read_deposits(session: Session = Depends(get_session)):
    deposits = session.exec(
    select(Fixed_Deposit).options(selectinload(Fixed_Deposit.customer)).where(Fixed_Deposit.customer_id == 1)
    ).all()
    result = []
    for dep in deposits:
        dep_data = dep.dict()
        print(dep_data)
        if dep.customer:
            dep_data["customer"] = dep.customer.dict()
        result.append(dep_data)

    return result


@app.post("/Nominee/")
def create_Nominee(Nominee : Nominee, session : Session = Depends(get_session)):
    session.add(Nominee)
    session.commit()
    session.refresh(Nominee)
    return Nominee

@app.get("/get-nominee")
def read_nominee(session: Session = Depends(get_session)):
    Nominees = session.exec(
    select(Nominee).options(selectinload(Nominee.customer)).where(Nominee.customer_id == 1)
    ).all()
    result = []
    for Nom in Nominees:
        Nom_data = Nom.dict()
        print(Nom_data)
        if Nom.customer:
            Nom_data["customer"] = Nom.customer.dict()
        result.append(Nom_data)

    return result

@app.post("/Netbanking/")
def create_Netbanking(Netbanking : Netbanking, session : Session = Depends(get_session)):
    session.add(Netbanking)
    session.commit()
    session.refresh(Netbanking)
    return Netbanking
@app.get("/get-Netbanking")
def read_netbanking(session: Session = Depends(get_session)):
    Netbankings = session.exec(
    select(Netbanking).options(selectinload(Netbanking.customer)).where(Netbanking.customer_id == 1)
    ).all()
    result = []
    for net in Netbankings:
        net_data = net.dict()
        print(net_data)
        if net.customer:
            net_data["customer"] = net.customer.dict()
        result.append(net_data)

    return result


@app.post("/Withdrawal/")
def create_Withdrawal(Withdrawal : Withdrawal, session : Session = Depends(get_session)):
    session.add(Withdrawal)
    session.commit()
    session.refresh(Withdrawal)
    return Withdrawal
@app.get("/get-withdrawal")
def read_Withdrawal(session: Session = Depends(get_session)):
    Withdrawals = session.exec(
    select(Withdrawal).options(selectinload(Withdrawal.atm)).where(Withdrawal.atm_id == 1)
    ).all()
    result = []
    for atm in Withdrawals:
        atm_data = atm.dict()
        print(atm_data)
        if atm.atm:
            atm_data["atm"] = atm.atm.dict()
        result.append(atm_data)

    return result



@app.post("/Transfer/")
def create_Transfer(transfer : Transfer, session : Session = Depends(get_session)):
    session.add(Transfer)
    session.commit()
    session.refresh(Transfer)
    return Transfer