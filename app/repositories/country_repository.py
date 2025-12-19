from app import db
from app.models.country import Country

class CountryRepository:
    @staticmethod
    def get_all():
        return Country.query.all()

    @staticmethod
    def get_by_id(id):
        return Country.query.get(id)

    @staticmethod
    def create(name, gdp, population):
        country = Country(name=name, gdp=gdp, population=population)
        db.session.add(country)
        db.session.commit()
        return country

    @staticmethod
    def update(id, name, gdp, population):
        country = Country.query.get(id)
        if country:
            country.name = name
            country.gdp = gdp
            country.population = population
            db.session.commit()
        return country

    @staticmethod
    def delete(id):
        country = Country.query.get(id)
        if country:
            db.session.delete(country)
            db.session.commit()
            return True
        return False
