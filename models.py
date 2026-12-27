from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class RobinsonList(db.Model):
    __tablename__ = 'robinson_list'

    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.Integer, nullable=False)
    value = db.Column(db.String(50), nullable=False) 
    processing_date = db.Column(db.DateTime())
    robinson = db.Column(db.Integer)

class Pokemon(db.Model):
    __tablename__ = 'pokemon'

    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    name = db.Column(db.String(50))