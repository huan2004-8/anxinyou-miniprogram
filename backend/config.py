import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'anxinyou-secret-key-2026'

    MYSQL_HOST = 'localhost'
    MYSQL_PORT = 3306
    MYSQL_USER = 'root'
    MYSQL_PASSWORD = 'root'
    MYSQL_DATABASE = 'anxinyou1'

    SQLALCHEMY_DATABASE_URI = f'mysql+pymysql://{MYSQL_USER}:{MYSQL_PASSWORD}@{MYSQL_HOST}:{MYSQL_PORT}/{MYSQL_DATABASE}?charset=utf8mb4&use_unicode=True&init_command=SET%20NAMES%20utf8mb4'
    SQLALCHEMY_TRACK_MODIFICATIONS = False

    JSON_AS_ASCII = False