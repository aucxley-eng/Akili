from app import create_app, db
from flask import Flask # Import Flask to use it as a type hint

#Creating app instance using the factory function
# Add ': Flask' here
app: Flask = create_app()

if __name__ == '__main__':
    with app.app_context():
        db.create_all() ## creating database tables
    app.run(debug=True)