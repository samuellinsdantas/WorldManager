from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.services.country_service import CountryService

bp = Blueprint('countries', __name__, url_prefix='/countries')

@bp.route('/')
def index():
    countries = CountryService.get_all_countries()
    return render_template('countries/index.html', countries=countries)

@bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        name = request.form['name']
        gdp = request.form['gdp']
        population = request.form['population']
        CountryService.create_country(name, float(gdp), int(population))
        flash('País criado com sucesso!')
        return redirect(url_for('countries.index'))
    return render_template('countries/form.html')

@bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    country = CountryService.get_country_by_id(id)
    if request.method == 'POST':
        name = request.form['name']
        gdp = request.form['gdp']
        population = request.form['population']
        CountryService.update_country(id, name, float(gdp), int(population))
        flash('País atualizado com sucesso!')
        return redirect(url_for('countries.index'))
    return render_template('countries/form.html', country=country)

@bp.route('/delete/<int:id>', methods=['POST'])
def delete(id):
    CountryService.delete_country(id)
    flash('País excluído com sucesso!')
    return redirect(url_for('countries.index'))
