from app import db

class Country(db.Model):
    __tablename__ = 'countries'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    gdp = db.Column(db.Float, nullable=False)
    population = db.Column(db.Integer, nullable=False)

    people = db.relationship('Person', backref='country', lazy=True)

    def to_dict(self):
        return {
            'id': self.id,
            'name': self.name,
            'gdp': self.gdp,
            'population': self.population
        }

    def __repr__(self):
        return f'<Country {self.name}>'
