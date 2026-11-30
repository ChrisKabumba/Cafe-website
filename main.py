from models import db
from forms import CreateCafeForm
from flask import Flask, render_template, redirect, url_for, flash
from flask_bootstrap import Bootstrap5
from urllib.parse import urlencode
from loadotenv import load_env
from requests.exceptions import HTTPError
import requests
import os
# Flask login for user auth and adding, deleting, ...

load_env()

CAFE_ENDPOINT = os.environ.get("CAFE_ENDPOINT")

app = Flask(__name__)
app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get("DATABASE_URI", "sqlite:///users.db")
Bootstrap5(app)
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def index():
    cafes = requests.get(CAFE_ENDPOINT+'all').json()['cafes']
    return render_template('index.html', cafes=cafes)

@app.route('/cafe/<int:id>')
def show_cafe(id):
    cafe = requests.get(CAFE_ENDPOINT+'cafe_id', params=urlencode(dict(id=id))).json()['cafe']
    return render_template('cafe.html', cafe=cafe)

@app.route('/add-cafe/', methods=['GET', 'POST'])
def add_cafe():
    form = CreateCafeForm()
    if form.validate_on_submit():
        data = {
            'can_take_calls': form.can_take_calls.data,
            'coffee_price': form.coffee_price.data,
            'has_sockets': form.has_sockets.data,
            'has_toilet': form.has_toilet.data,
            'has_wifi': form.has_wifi.data,
            'img_url': form.img_url.data,
            'location': form.location.data,
            'map_url': form.map_url.data,
            'name': form.name.data,
            'seats': form.seats.data
        }
        response = requests.post(CAFE_ENDPOINT+'add', data=urlencode(data))

        try:
            response.raise_for_status()
            flash("Added new cafe successfully", "success")  
        except HTTPError:
            flash("Failed to add new cafe", "error")

        return redirect(url_for('add_cafe'))

    return render_template('add_cafe.html', form=form)

@app.route('/delete-cafe/')
def get_listing_del_caf():
    return ""

@app.route('/confirm-delete/<int:id>')
def delete(id):
    return ""


if __name__ == "__main__":
    app.run(debug=True, port=5003)