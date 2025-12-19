from app.repositories.country_repository import CountryRepository

class CountryService:
    @staticmethod
    def get_all_countries():
        return CountryRepository.get_all()

    @staticmethod
    def get_country_by_id(id):
        return CountryRepository.get_by_id(id)

    @staticmethod
    def create_country(name, gdp, population):
        return CountryRepository.create(name, gdp, population)

    @staticmethod
    def update_country(id, name, gdp, population):
        return CountryRepository.update(id, name, gdp, population)

    @staticmethod
    def delete_country(id):
        return CountryRepository.delete(id)
