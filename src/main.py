from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta
from typing import List

from .database import engine, get_db, Base
from .models import User, Transaction
from .schemas import (
    UserLogin, Token, TransactionCreate, 
    TransactionResponse, TransactionResult, UserBalance
)
from .auth import (
    authenticate_user, create_access_token, 
    get_current_user, get_password_hash,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Banking API",
    description="API para gerenciamento de transações bancárias com autenticação JWT",
    version="1.0.0"
)


@app.on_event("startup")
async def startup_event():
    """Initialize database with default user"""
    db = next(get_db())
    
    # Check if default user exists
    default_user = db.query(User).filter(User.username == "admin").first()
    
    if not default_user:
        # Create default user
        new_user = User(
            username="admin",
            password_hash=get_password_hash("admin123"),
            balance=1000.0
        )
        db.add(new_user)
        db.commit()
        print("✅ Default user created: username='admin', password='admin123', balance=1000.0")
    else:
        print("✅ Default user already exists")


@app.get("/")
async def root():
    """Welcome endpoint"""
    return {
        "message": "Welcome to Banking API",
        "docs": "/docs",
        "default_credentials": {
            "username": "admin",
            "password": "admin123"
        }
    }


@app.post("/login", response_model=Token)
async def login(user_login: UserLogin, db: Session = Depends(get_db)):
    """
    Login endpoint - authenticate user and return JWT token
    
    Default credentials:
    - username: admin
    - password: admin123
    """
    user = authenticate_user(db, user_login.username, user_login.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, expires_delta=access_token_expires
    )
    
    return {"access_token": access_token, "token_type": "bearer"}


@app.post("/transactions", response_model=TransactionResult)
async def create_transaction(
    transaction: TransactionCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Create a new transaction (deposit or withdraw)
    
    - **deposit**: Add money to account
    - **withdraw**: Remove money from account (requires sufficient balance)
    """
    
    # Validate withdraw operation
    if transaction.type == "withdraw":
        if current_user.balance < transaction.amount:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Insufficient balance. Current balance: {current_user.balance:.2f}"
            )
        current_user.balance -= transaction.amount
    
    # Process deposit
    elif transaction.type == "deposit":
        current_user.balance += transaction.amount
    
    # Create transaction record
    new_transaction = Transaction(
        user_id=current_user.id,
        type=transaction.type,
        amount=transaction.amount
    )
    
    db.add(new_transaction)
    db.commit()
    db.refresh(new_transaction)
    db.refresh(current_user)
    
    return TransactionResult(
        message=f"Transaction {transaction.type} completed successfully",
        new_balance=current_user.balance,
        transaction=TransactionResponse.from_orm(new_transaction)
    )


@app.get("/transactions", response_model=List[TransactionResponse])
async def get_transactions(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """
    Get all transactions for the authenticated user
    
    Returns transaction history ordered by most recent first
    """
    transactions = db.query(Transaction).filter(
        Transaction.user_id == current_user.id
    ).order_by(Transaction.timestamp.desc()).all()
    
    return transactions


@app.get("/balance", response_model=UserBalance)
async def get_balance(current_user: User = Depends(get_current_user)):
    """
    Get current user balance
    """
    return UserBalance(
        username=current_user.username,
        balance=current_user.balance
    )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
