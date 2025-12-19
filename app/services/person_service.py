from app.repositories.person_repository import PersonRepository
from app.repositories.country_repository import CountryRepository

class PersonService:
    @staticmethod
    def get_all_people():
        return PersonRepository.get_all()

    @staticmethod
    def get_person_by_id(id):
        return PersonRepository.get_by_id(id)

    @staticmethod
    def create_person(name, age, occupation, country_id):
        person = PersonRepository.create(name, age, occupation, country_id)
        if person:
            country = CountryRepository.get_by_id(country_id)
            if country:
                CountryRepository.update(country.id, country.name, country.gdp, country.population + 1)
        return person

    @staticmethod
    def update_person(id, name, age, occupation, country_id):
        old_person = PersonRepository.get_by_id(id)
        old_country_id = old_person.country_id if old_person else None
        
        person = PersonRepository.update(id, name, age, occupation, country_id)
        
        if person and old_country_id != country_id:
            if old_country_id:
                old_country = CountryRepository.get_by_id(old_country_id)
                if old_country:
                    CountryRepository.update(old_country.id, old_country.name, old_country.gdp, old_country.population - 1)
            new_country = CountryRepository.get_by_id(country_id)
            if new_country:
                CountryRepository.update(new_country.id, new_country.name, new_country.gdp, new_country.population + 1)
        return person

    @staticmethod
    def delete_person(id):
        person = PersonRepository.get_by_id(id)
        country_id = person.country_id if person else None
        
        success = PersonRepository.delete(id)
        if success and country_id:
            country = CountryRepository.get_by_id(country_id)
            if country:
                CountryRepository.update(country.id, country.name, country.gdp, country.population - 1)
        return success
