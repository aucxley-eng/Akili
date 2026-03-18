import os 

class Config:
    # Using a relative path so the database file is created inside the oop_app folder
    basedir = os.path.abspath(os.path.dirname(__file__))
    

    SQLALCHEMY_DATABASE_URI = 'sqlite:///' + os.path.join(basedir, 'users.db')
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False