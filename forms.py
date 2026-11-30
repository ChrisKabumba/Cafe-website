from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField, BooleanField, URLField
from wtforms.validators import InputRequired, Length, URL, DataRequired

class CreateCafeForm(FlaskForm):
    name = StringField("Name", validators=[DataRequired(), Length(max=250)])
    img_url = URLField("Image URL", validators=[DataRequired(), URL(), Length(max=500)])
    map_url = URLField("Map URL", validators=[DataRequired(), URL(), Length(max=250)])
    seats = StringField("Seats", validators=[DataRequired(), Length(max=250)])
    location = StringField("Location", validators=[DataRequired(), Length(max=250)])
    coffee_price = StringField("Coffee price?", validators=[DataRequired(), Length(max=250)])
    can_take_calls = BooleanField("Can take calls?", validators=[InputRequired()])
    has_sockets = BooleanField("Has sockets?", validators=[InputRequired()])
    has_toilet = BooleanField("Has toilets?", validators=[InputRequired()])
    has_wifi = BooleanField("Has WiFi?", validators=[InputRequired()])
    submit = SubmitField('Submit')