from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.services.person_service import PersonService
from app.services.country_service import CountryService

bp = Blueprint('people', __name__, url_prefix='/people')

@bp.route('/')
def index():
    people = PersonService.get_all_people()
    return render_template('people/index.html', people=people)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        occupation = request.form['occupation']
        country_id = request.form['country_id']
        PersonService.create_person(name, int(age), occupation, int(country_id))
        flash('Pessoa criada com sucesso!')
        return redirect(url_for('people.index'))
    countries = CountryService.get_all_countries()
    return render_template('people/form.html', countries=countries)

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    person = PersonService.get_person_by_id(id)
    if request.method == 'POST':
        name = request.form['name']
        age = request.form['age']
        occupation = request.form['occupation']
        country_id = request.form['country_id']
        PersonService.update_person(id, name, int(age), occupation, int(country_id))
        flash('Pessoa atualizada com sucesso!')
        return redirect(url_for('people.index'))
    countries = CountryService.get_all_countries()
    return render_template('people/form.html', person=person, countries=countries)

@bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    PersonService.delete_person(id)
    flash('Pessoa excluída com sucesso!')
    return redirect(url_for('people.index'))
