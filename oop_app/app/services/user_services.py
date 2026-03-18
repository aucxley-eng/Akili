from werkzeug.security import generate_password_hash, check_password_hash
from app.models.user_model import User
from app import db
from typing import Dict, Tuple, Union

#  defining the input 'data' as a Dictionary with Strings for both keys and values
#  defining the return type as a Tuple containing a Dictionary and an Integer (status code)
def create_new_user(data: Dict[str, str]) -> Tuple[Dict[str, str], int]: ##not realy neccesary but pylance was complaining about the types of 'data' and the return value, so I added type hints for clarity
    
    # Extracting data (Pylance now knows these are strings because we hinted 'data')
    first_name = data.get('first_name')
    last_name = data.get('last_name')
    email = data.get('email')
    password = data.get('password')
    confirm_password = data.get('confirm_password')

    # Validation: does the password match?
    if password != confirm_password:
        return {"error": "Passwords don't match"}, 400
    
    # Email Validation
    if User.query.filter_by(email=email).first():
        return {"error": "Email already registered"}, 400
    
    # Hash password
    hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
    
    # Creating user and saving
    new_user = User(
        first_name=first_name,
        last_name=last_name,
        email=email,
        password=hashed_password
    )
    db.session.add(new_user)
    db.session.commit()

    return {"message": "User created successfully"}, 201


def authenticate_user(data: Dict[str, str]) -> Tuple[Dict[str, str], int]:
    email = data.get('email')
    password = data.get('password')

    # Find user
    user = User.query.filter_by(email=email).first()

    # Password check
    if user and check_password_hash(user.password, password):
        return {"message": "Login successful"}, 200
    
    return {"error": "Invalid email or password"}, 401