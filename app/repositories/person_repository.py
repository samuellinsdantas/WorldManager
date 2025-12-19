from app import db
from app.models.person import Person

class PersonRepository:
    @staticmethod
    def get_all():
        return Person.query.all()

    @staticmethod
    def get_by_id(id):
        return Person.query.get(id)

    @staticmethod
    def create(name, age, occupation, country_id):
        person = Person(name=name, age=age, occupation=occupation, country_id=country_id)
        db.session.add(person)
        db.session.commit()
        return person

    @staticmethod
    def update(id, name, age, occupation, country_id):
        person = Person.query.get(id)
        if person:
            person.name = name
            person.age = age
            person.occupation = occupation
            person.country_id = country_id
            db.session.commit()
        return person

    @staticmethod
    def delete(id):
        person = Person.query.get(id)
        if person:
            db.session.delete(person)
            db.session.commit()
            return True
        return False
    
    @staticmethod
    def get_by_country(country_id):
        return Person.query.filter_by(country_id=country_id).all()
