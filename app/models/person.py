from app import db

class Person(db.Model):
    __tablename__ = 'people'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    age = db.Column(db.Integer, nullable=False)
    occupation = db.Column(db.String(100), nullable=False)
    
    country_id = db.Column(db.Integer, db.ForeignKey('countries.id'), nullable=False)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'age': self.age,
            'occupation': self.occupation,
            'country_id': self.country_id,
            'country_name': self.country.name if self.country else None
        }

    def __repr__(self):
        return f'<Person {self.name}>'
