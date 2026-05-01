import os

class Config:
    SECRET_KEY = 'dev-key-123'
    SQLALCHEMY_DATABASE_URI = "mysql+pymysql://flask_user:flask123@localhost:3306/flask_mvc"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
