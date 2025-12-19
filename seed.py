from app import create_app, db
from app.models.country import Country
from app.models.person import Person

def seed_data():
    app = create_app()
    with app.app_context():
        db.drop_all()
        db.create_all()

        brasil = Country(name='Brasil', gdp=1608.0, population=3)
        eua = Country(name='Estados Unidos', gdp=22996.0, population=2)
        japao = Country(name='Japão', gdp=4937.0, population=1)

        db.session.add_all([brasil, eua, japao])
        db.session.commit()

        people = [
            Person(name='Samuel Lins', age=25, occupation='Desenvolvedor', country_id=brasil.id),
            Person(name='Renato Pessoa Cariani', age=49, occupation='Químico', country_id=brasil.id),
            Person(name='Lord Vinheteiro', age=45, occupation='Pianista', country_id=brasil.id),
            Person(name='John Doe', age=35, occupation='Analista', country_id=eua.id),
            Person(name='Jane Smith', age=28, occupation='Designer', country_id=eua.id),
            Person(name='Fabio Akita', age=60, occupation='Desenvolvedor', country_id=japao.id),
        ]

        db.session.add_all(people)
        db.session.commit()
        print("Banco de dados populado com sucesso")

if __name__ == '__main__':
    seed_data()
