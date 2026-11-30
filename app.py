import os
from flask import Flask, render_template
from models import db, Producto

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(
    __name__,
    static_folder=os.path.join(BASE_DIR, 'static'),
    template_folder=os.path.join(BASE_DIR, 'templates'),
)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tienda.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

IMAGEN_POR_DEFECTO = 'shorts1.jpg'


def cargar_y_sincronizar_productos():
    if Producto.query.first() is None:
        productos_ejemplo = [
            Producto(
                marca='FEAR OF GOD ESSENTIALS',
                nombre='Essentials Sweatshort',
                talle='M',
                precio=120.00,
                precio_anterior=150.00,
                en_oferta=True,
                imagen=IMAGEN_POR_DEFECTO,
            ),
            Producto(
                marca='RICK OWENS',
                nombre='Rick Owens Geobasket',
                talle='42',
                precio=450.00,
                precio_anterior=600.00,
                en_oferta=True,
                imagen=IMAGEN_POR_DEFECTO,
            ),
            Producto(
                marca='SUPREME',
                nombre='Supreme Box Logo Beanie',
                talle='Único',
                precio=80.00,
                precio_anterior=None,
                en_oferta=False,
                imagen=IMAGEN_POR_DEFECTO,
            ),
        ]
        db.session.add_all(productos_ejemplo)
        db.session.commit()
    else:
        # Actualiza productos existentes que tengan nombres viejos o vacíos
        Producto.query.filter(
            (Producto.imagen.is_(None))
            | (Producto.imagen == '')
            | (Producto.imagen.like('%images%'))
        ).update({Producto.imagen: IMAGEN_POR_DEFECTO}, synchronize_session=False)
        db.session.commit()


with app.app_context():
    db.create_all()
    cargar_y_sincronizar_productos()


@app.route('/')
def inicio():
    productos = Producto.query.all()
    por_marca = {}
    for p in productos:
        por_marca.setdefault(p.marca, []).append(p)
    return render_template('index.html', por_marca=por_marca)


if __name__ == '__main__':
    app.run(debug=True)