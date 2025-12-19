from app import create_app, db
from app.models.country import Country
from app.models.person import Person

app = create_app()

@app.shell_context_processor
def make_shell_context():
    return {'db': db, 'Country': Country, 'Person': Person}

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
