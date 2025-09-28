from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import String, Boolean, Integer, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = "user"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password: Mapped[str] = mapped_column(String(255), nullable=False)
    first_name: Mapped[str] = mapped_column(String(50), nullable=False)
    last_name: Mapped[str] = mapped_column(String(50), nullable=False)
    is_active: Mapped[bool] = mapped_column(Boolean(), nullable=False, default=True)

    # Relación One-to-Many con Favorite
    favorites = relationship("Favorite", back_populates="user", cascade="all, delete-orphan")

    def serialize(self):
        return {
            "id": self.id,
            "email": self.email,
            "first_name": self.first_name,
            "last_name": self.last_name,
            "is_active": self.is_active,
        }

    def __repr__(self):
        return f'<User {self.email}>'


class Character(db.Model):
    __tablename__ = "character"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    gender: Mapped[str] = mapped_column(String(20), nullable=True)
    birth_year: Mapped[str] = mapped_column(String(20), nullable=True)
    eye_color: Mapped[str] = mapped_column(String(20), nullable=True)
    hair_color: Mapped[str] = mapped_column(String(20), nullable=True)
    height: Mapped[str] = mapped_column(String(20), nullable=True)
    mass: Mapped[str] = mapped_column(String(20), nullable=True)

    # Relación One-to-Many con Favorite
    favorites = relationship("Favorite", back_populates="character", cascade="all, delete-orphan")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "gender": self.gender,
            "birth_year": self.birth_year,
            "eye_color": self.eye_color,
            "hair_color": self.hair_color,
            "height": self.height,
            "mass": self.mass,
        }

    def __repr__(self):
        return f'<Character {self.name}>'


class Planet(db.Model):
    __tablename__ = "planet"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    climate: Mapped[str] = mapped_column(String(50), nullable=True)
    population: Mapped[str] = mapped_column(String(50), nullable=True)  # Cambio a String para manejar "unknown"
    terrain: Mapped[str] = mapped_column(String(50), nullable=True)
    diameter: Mapped[str] = mapped_column(String(50), nullable=True)
    gravity: Mapped[str] = mapped_column(String(50), nullable=True)

    # Relación One-to-Many con Favorite
    favorites = relationship("Favorite", back_populates="planet", cascade="all, delete-orphan")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "climate": self.climate,
            "population": self.population,
            "terrain": self.terrain,
            "diameter": self.diameter,
            "gravity": self.gravity,
        }

    def __repr__(self):
        return f'<Planet {self.name}>'


class Vehicle(db.Model):
    __tablename__ = "vehicle"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(120), nullable=False, unique=True)
    model: Mapped[str] = mapped_column(String(120), nullable=True)
    manufacturer: Mapped[str] = mapped_column(String(120), nullable=True)
    crew: Mapped[str] = mapped_column(String(20), nullable=True)  # String para manejar "unknown"
    passengers: Mapped[str] = mapped_column(String(20), nullable=True)  # String para manejar "unknown"
    vehicle_class: Mapped[str] = mapped_column(String(50), nullable=True)
    length: Mapped[str] = mapped_column(String(50), nullable=True)

    # Relación One-to-Many con Favorite
    favorites = relationship("Favorite", back_populates="vehicle", cascade="all, delete-orphan")

    def serialize(self):
        return {
            "id": self.id,
            "name": self.name,
            "model": self.model,
            "manufacturer": self.manufacturer,
            "crew": self.crew,
            "passengers": self.passengers,
            "vehicle_class": self.vehicle_class,
            "length": self.length,
        }

    def __repr__(self):
        return f'<Vehicle {self.name}>'


class Favorite(db.Model):
    __tablename__ = "favorite"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(Integer, ForeignKey("user.id"), nullable=False)
    
    # Solo uno de estos puede tener valor (no todos a la vez)
    character_id: Mapped[int] = mapped_column(Integer, ForeignKey("character.id"), nullable=True)
    planet_id: Mapped[int] = mapped_column(Integer, ForeignKey("planet.id"), nullable=True)
    vehicle_id: Mapped[int] = mapped_column(Integer, ForeignKey("vehicle.id"), nullable=True)

    # Relaciones Many-to-One
    user = relationship("User", back_populates="favorites")
    character = relationship("Character", back_populates="favorites")
    planet = relationship("Planet", back_populates="favorites")
    vehicle = relationship("Vehicle", back_populates="favorites")

    def serialize(self):
        favorite_data = {
            "id": self.id,
            "user_id": self.user_id,
        }
        
        # Agregar el tipo de favorito que no sea None
        if self.character_id:
            favorite_data["character"] = self.character.serialize()
        elif self.planet_id:
            favorite_data["planet"] = self.planet.serialize()
        elif self.vehicle_id:
            favorite_data["vehicle"] = self.vehicle.serialize()
            
        return favorite_data

    def __repr__(self):
        if self.character_id:
            return f'<Favorite: User {self.user_id} likes Character {self.character_id}>'
        elif self.planet_id:
            return f'<Favorite: User {self.user_id} likes Planet {self.planet_id}>'
        elif self.vehicle_id:
            return f'<Favorite: User {self.user_id} likes Vehicle {self.vehicle_id}>'
        return f'<Favorite {self.id}>'