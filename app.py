from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from dotenv import load_dotenv
from model import db, Bands, Members, Albums, Genres, BandGenres, BandAlbums, admin
from flask_admin.contrib.sqla import ModelView
import os

# Create our Flask app object
app = Flask(__name__)

# Configure the flask app instance
CONFIG_TYPE = os.getenv('CONFIG_TYPE', default='config.DevelopmentConfig')
app.config.from_object(CONFIG_TYPE)

# Create an instance of SQLAlchemy as our db object
db.init_app(app)

admin.init_app(app)
admin.add_view(ModelView(Bands, db.session, category="Bands"))
admin.add_view(ModelView(Members, db.session, category="Members"))
admin.add_view(ModelView(Albums, db.session, category="Albums"))
admin.add_view(ModelView(Genres, db.session, category="Genres"))
admin.add_view(ModelView(BandGenres, db.session, category="BGenres"))
admin.add_view(ModelView(BandAlbums, db.session, category="BALbums"))


# ==========================
# ROUTES
# ==========================

# Home page view


@app.route('/')
def index():
    return render_template('index.html')


@app.route('/bands/view')
def view_by_band():
    bands = Bands.query.all()
    return render_template('display_by_band.html', bands=bands)


@app.route('/bands/view/<int:id>')
def view_band(id):
    band = Bands.query.get_or_404(id)
    return render_template('view_band.html', band=band)


# @app.route('/bands/add', methods=['GET', 'POST'])
# def add_band():
#     if request.method == 'POST':
#         new_band = Bands(
#             BandName=request.form['bandname'],
#             FormedYear=request.form['formedyear'],
#             HomeLocation=request.form['homelocation']
#         )
#         db.session.add(new_band)
#         db.session.commit()
#         return redirect(url_for('index'))
#     return render_template('add_band.html')
@app.route("/bands/add", methods=["GET", "POST"])
def add_band():
    if request.method == "POST":
        new_band = Bands(
            BandName=request.form['bandname'],
            FormedYear=request.form['formedyear'],
            HomeLocation=request.form['homelocation']
        )
        db.session.add(new_band)
        db.session.flush() 

        selected_genre_ids = request.form.getlist("genres")
        print(selected_genre_ids)
        for g_id in selected_genre_ids:
            # match g_id:
            #     case
    
            band_genre = BandGenres(BandID=new_band.BandID, GenreID=int(g_id))
            db.session.add(band_genre)

        db.session.commit()
        return redirect(url_for("index"))
    all_genres = Genres.query.order_by(Genres.GenreName).all()
    return render_template("add_band.html", genres=all_genres)


@app.route('/members/add', methods=['GET', 'POST'])
def add_member():
    bands = Bands.query.all()  # Students see querying with relationships
    if request.method == 'POST':
        new_member = Members(
            MemberName=request.form['membername'],
            MainPosition=request.form['mainposition'],
            BandID=request.form['bandid']
        )
        db.session.add(new_member)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_member.html', bands=bands)


@app.route('/albums/add', methods=['GET', 'POST'])
def add_album():
    bands = Bands.query.all()
    if request.method == 'POST':
        new_album = Albums(
            AlbumTitle=request.form['albumtitle'],
            ReleaseYear=request.form['releaseyear'],
        )
        db.session.add(new_album)
        db.session.flush()

        selected_band_ids = request.form.getlist('bands')
        for b_id in selected_band_ids:
            if b_id:
                band_album = BandAlbums(BandID=int(b_id), AlbumID=new_album.AlbumID)
                db.session.add(band_album)
        db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_album.html', bands=bands)

@app.route('/genres/add', methods=['GET', 'POST'])
def add_genre():
    if request.method == 'POST':
        genre_name = request.form['genrename'].strip()
        #only add if it doesn't already exist
        existing = Genres.query.filter_by(GenreName=genre_name).first()
        if genre_name and not existing:
            new_genre = Genres(GenreName=genre_name)
            db.session.add(new_genre)
            db.session.commit()
        return redirect(url_for('index'))
    return render_template('add_genre.html')


# Create DB and tables if they don't exist
with app.app_context():
    db.create_all()

# Run the app if this file is launched via Python (instead of flask run --debug)
if __name__ == '__main__':
    app.run(debug=True)
