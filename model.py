from flask_sqlalchemy import SQLAlchemy
from flask_admin import Admin

db = SQLAlchemy()

admin = Admin()


class Bands(db.Model):
    BandID = db.Column(db.Integer, primary_key=True)
    BandName = db.Column(db.String(80), nullable=False)
    FormedYear = db.Column(db.Integer)
    HomeLocation = db.Column(db.String(80))
    # Relationship: One band has many members + albums
    members = db.relationship('Members', backref='band', lazy=True)
    albums = db.relationship('BandAlbums', backref='band', lazy=True)
    genres = db.relationship('BandGenres', backref='band', lazy=True)


class Members(db.Model):
    MemberID = db.Column(db.Integer, primary_key=True)
    BandID = db.Column(db.Integer, db.ForeignKey(
        'bands.BandID'), nullable=False)
    MemberName = db.Column(db.String(80), nullable=False)
    MainPosition = db.Column(db.String(80))


class Albums(db.Model):
    AlbumID = db.Column(db.Integer, primary_key=True)
    bands = db.relationship('BandAlbums', backref='album', lazy=True)
    AlbumTitle = db.Column(db.String(80), nullable=False)
    ReleaseYear = db.Column(db.Integer)


class Genres(db.Model):
    GenreID = db.Column(db.Integer, primary_key=True)
    GenreName = db.Column(db.String(80), unique=True, nullable=False)
    bands = db.relationship('BandGenres', backref='genre', lazy=True)


class BandGenres(db.Model):
    BandGenresID = db.Column(db.Integer, primary_key=True)
    BandID = db.Column(db.Integer, db.ForeignKey('bands.BandID'), nullable=False)
    GenreID = db.Column(db.Integer, db.ForeignKey('genres.GenreID'), nullable=False)

class BandAlbums(db.Model):
    BandAlbumID = db.Column(db.Integer, primary_key=True)
    BandID = db.Column(db.Integer, db.ForeignKey('bands.BandID'), nullable=False)
    AlbumID = db.Column(db.Integer, db.ForeignKey('albums.AlbumID'), nullable=False)
    