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
                nombre='FOG Essentials shorts',
                talle='M',
                precio=120.00,
                precio_anterior=150.00,
                en_oferta=True,
                imagen='essShort.webp',
            ),
            Producto(
                 marca='FEAR OF GOD ESSENTIALS',
                 nombre='FOG Essentials Hoodie Beige',
                 talle='S',
                 precio=150.00,
                 precio_anterior=250.00,
                 en_oferta=True,
                 imagen='essBuzo.webp',
             ),
             Producto(
                 marca='FEAR OF GOD ESSENTIALS',
                 nombre='FOG Essentials T-shirt Black',
                 talle='S',
                 precio=70.00,
                 precio_anterior=None,
                 en_oferta=False,
                 imagen='essRemera.webp',
             ),           
            Producto(
                 marca='FEAR OF GOD ESSENTIALS',
                 nombre='FOG Essentials Hoodie Beige',
                 talle='S',
                 precio=150.00,
                 precio_anterior=250.00,
                 en_oferta=True,
                 imagen='essBuzo2.webp',
             ),            
             Producto(
                 marca='FEAR OF GOD ESSENTIALS',
                 nombre='FOG Essentials Pants Grey',
                 talle='M',
                 precio=140.00,
                 precio_anterior=None,
                 en_oferta=False,
                 imagen='essPantsG.webp',
             ),                         
             Producto(
                 marca='FEAR OF GOD ESSENTIALS',
                 nombre='FOG Essentials Pants Black',
                 talle='XL',
                 precio=110.00,
                 precio_anterior=None,
                 en_oferta=False,
                 imagen='essPantsN2.webp',
             ),                              
            Producto(
                marca='FEAR OF GOD ESSENTIALS',  # Debe ser idéntico
                nombre="FOG Essentials hoodie",
                talle='L',
                precio=160.00,
                precio_anterior=None,  # Si no está en oferta
                en_oferta=False,
                imagen='essentialsNegro.webp',
            ),
            Producto(
                marca='AMIRI',
                nombre='Amiri Hoodie Black',
                talle='S',
                precio=450.00,
                precio_anterior=600.00,
                en_oferta=True,
                imagen='hoodieAmiri.webp',
            ),
            Producto(
                marca='AMIRI',
                nombre='Amiri Jackets Black',
                talle='M',
                precio=950.00,
                precio_anterior=None,
                en_oferta=False,
                imagen='jacketAmiri.webp',
            ),            
            Producto(
                marca='AMIRI',
                nombre='Amiri Pants Black',
                talle='L',
                precio=500.00,
                precio_anterior=None,
                en_oferta=False,
                imagen='pantsAmiri.webp',
            ),        
            Producto(
                marca='AMIRI',
                nombre='Amiri Tshirt Black',
                talle='S',
                precio=370.00,
                precio_anterior=405.00,
                en_oferta=True,
                imagen='tshirtAmiri.webp',
            ),                
            Producto(
                marca='AMIRI',
                nombre='Amiri hoodie Blue',
                talle='M',
                precio=660.00,
                precio_anterior=700.00,
                en_oferta=True,
                imagen='hoodie2Amiri.webp',
            ),                
            Producto(
                marca='SP5DER',
                nombre='SP5DER Hoodie Grey',
                talle='S',
                precio=230.00,
                precio_anterior=None,
                en_oferta=False,
                imagen='sphoodie.webp',
            ),
            Producto(
                marca='SP5DER',
                nombre='SP5DER Pants Grey',
                talle='M',
                precio=280.00,
                precio_anterior=None,
                en_oferta=False,
                imagen='sppants.webp',
            ),
            Producto(
                marca='SP5DER',
                nombre='SP5DER Hoodie Black',
                talle='S',
                precio=240.00,
                precio_anterior=None,
                en_oferta=False,
                imagen='sphoodie2.webp',
            ),
            Producto(
                 marca='SP5DER',
                 nombre='SP5DER Hoodie Brown',
                 talle='M',
                 precio=377.00,
                 precio_anterior=None,
                 en_oferta=False,
                 imagen='sphoodie3.webp',
             ),    
            Producto(
                 marca='SP5DER',
                 nombre='SP5DER Tshirt Beige',
                 talle='S',
                 precio=129.00,
                 precio_anterior=None,
                 en_oferta=False,
                 imagen='sptshirt.webp',
             ),   
            Producto(
                 marca='SP5DER',
                 nombre='SP5DER Hoodie Black',
                 talle='L',
                 precio=422.00,
                 precio_anterior=None,
                 en_oferta=False,
                 imagen='sphoodie4.webp',
             ),               
                Producto(
                 marca='CORTEIZ',
                 nombre='CORTEIZ Hoodie Black',
                 talle='M',
                 precio=466.00,
                 precio_anterior=None,
                 en_oferta=False,
                 imagen='corteizhoodie.webp',
             ),   
                    Producto(
                 marca='CORTEIZ',
                 nombre='CORTEIZ Tshirt Black',
                 talle='S',
                 precio=146.00,
                 precio_anterior=None,
                 en_oferta=False,
                 imagen='corteizhoodie.webp',
             ),      
                    Producto(
                 marca='CORTEIZ',
                 nombre='CORTEIZ Tshirt Black',
                 talle='S',
                 precio=120.00,
                 precio_anterior=None,
                 en_oferta=False,
                 imagen='corteiztshirt2.webp',
             ),            
                    Producto(
                 marca='CORTEIZ',
                 nombre='CORTEIZ Pants Black',
                 talle='XL',
                 precio=348.00,
                 precio_anterior=None,
                 en_oferta=False,
                 imagen='corteizpants.webp',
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