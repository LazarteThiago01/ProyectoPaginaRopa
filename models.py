from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Producto(db.Model):
    __tablename__ = 'productos'

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(120), nullable=False)
    marca = db.Column(db.String(80), nullable=False)          # Ej: RICK OWENS, SUPREME o tu marca
    descripcion = db.Column(db.Text, nullable=True)
    precio = db.Column(db.Float, nullable=False)
    precio_anterior = db.Column(db.Float, nullable=True)    # Si tiene valor, se muestra tachado
    en_oferta = db.Column(db.Boolean, default=False)        # Para mostrar "Sale" / "Oferta"
    talle = db.Column(db.String(20), nullable=False)
    stock = db.Column(db.Integer, default=0)
    imagen = db.Column(db.String(200), default='default.jpg')

    def __repr__(self):
        return f'<Producto {self.nombre}>'