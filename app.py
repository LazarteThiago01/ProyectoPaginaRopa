import os
from flask import Flask, render_template, request, redirect, url_for, session
from models import db, Producto

BASE_DIR = os.path.abspath(os.path.dirname(__file__))

app = Flask(
    __name__,
    static_folder=os.path.join(BASE_DIR, 'static'),
    template_folder=os.path.join(BASE_DIR, 'templates'),
)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tienda.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.secret_key = 'streetwear-secret-key'

db.init_app(app)

NOMBRE_TIENDA = 'Burzaco Drops'
IMAGEN_POR_DEFECTO = 'essShort.webp'
TALLES_LISTA = ['SMALL', 'MEDIUM', 'LARGE', 'XL']
UMBRAL_ENVIO_GRATIS = 500.00


def _calcular_resumen_carrito():
    carrito = session.get('carrito', [])
    total_unidades = sum(int(item.get('cantidad', 1)) for item in carrito)
    subtotal = sum(float(item.get('precio', 0)) * int(item.get('cantidad', 1)) for item in carrito)
    restante = max(0.0, UMBRAL_ENVIO_GRATIS - subtotal)
    porcentaje = min(100, int((subtotal / UMBRAL_ENVIO_GRATIS) * 100)) if UMBRAL_ENVIO_GRATIS > 0 else 0
    return carrito, total_unidades, subtotal, restante, porcentaje


@app.context_processor
def inyectar_tienda():
    carrito, total_unidades, subtotal, restante, porcentaje = _calcular_resumen_carrito()
    abrir_carrito = bool(session.pop('abrir_carrito', False))
    return {
        'nombre_tienda': NOMBRE_TIENDA,
        'carrito_drawer': carrito,
        'total_unidades_carrito': total_unidades,
        'subtotal_carrito': subtotal,
        'restante_envio_gratis': restante,
        'porcentaje_envio_gratis': porcentaje,
        'abrir_carrito': abrir_carrito,
    }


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
                marca='FEAR OF GOD ESSENTIALS',
                nombre='FOG Essentials hoodie',
                talle='L',
                precio=160.00,
                precio_anterior=None,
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
            Producto(
                marca='Sneakers',
                nombre='Nike Mind 001',
                talle='9',
                precio=216.00,
                precio_anterior=None,
                en_oferta=False,
                imagen='nikemind.webp',
            ),
            Producto(
                marca='Sneakers',
                nombre='Nike Jordan 13',
                talle='10',
                precio=252.00,
                precio_anterior=None,
                en_oferta=False,
                imagen='nikejordan13.webp',
            ),
            Producto(
                marca='Sneakers',
                nombre='Nike Jordan 4 Retro',
                talle='9',
                precio=456.00,
                precio_anterior=None,
                en_oferta=False,
                imagen='nikejordan4.webp',
            ),
            Producto(
                marca='Sneakers',
                nombre='Nike Jordan 1 Low',
                talle='11',
                precio=995.00,
                precio_anterior=None,
                en_oferta=False,
                imagen='nikejordan1.webp',
            ),
            Producto(
                marca='Sneakers',
                nombre='Acsis Gel 1130',
                talle='9',
                precio=124.00,
                precio_anterior=None,
                en_oferta=False,
                imagen='acsis.webp',
            ),
            Producto(
                marca='Sneakers',
                nombre='Nike Air Max 95',
                talle='9',
                precio=275.00,
                precio_anterior=None,
                en_oferta=False,
                imagen='nikeair.webp',
            ),
        ]
        db.session.add_all(productos_ejemplo)
        db.session.commit()
    else:
        Producto.query.filter(
            (Producto.imagen.is_(None))
            | (Producto.imagen == '')
            | (Producto.imagen.like('%images%'))
            | (Producto.imagen == 'shorts1.jpg')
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


@app.route('/producto/<int:producto_id>')
def detalle_producto(producto_id):
    producto = Producto.query.get_or_404(producto_id)
    talle_db = (producto.talle or '').upper()
    return render_template(
        'producto.html',
        producto=producto,
        talles=TALLES_LISTA,
        talle_db=talle_db,
    )


@app.route('/carrito/agregar/<int:producto_id>', methods=['POST'])
def agregar_al_carrito(producto_id):
    producto = Producto.query.get_or_404(producto_id)
    talle = (
        request.form.get('talle')
        or request.form.get('talle_fallback')
        or producto.talle
        or 'Único'
    )
    next_url = request.form.get('next') or url_for('detalle_producto', producto_id=producto.id)

    carrito = session.get('carrito', [])
    for item in carrito:
        if int(item['id']) == int(producto.id) and str(item['talle']) == str(talle):
            item['cantidad'] = int(item.get('cantidad', 1)) + 1
            break
    else:
        carrito.append({
            'id': producto.id,
            'nombre': producto.nombre,
            'marca': producto.marca,
            'talle': talle,
            'precio': float(producto.precio),
            'precio_anterior': float(producto.precio_anterior) if producto.precio_anterior else None,
            'imagen': producto.imagen or IMAGEN_POR_DEFECTO,
            'cantidad': 1,
        })

    session['carrito'] = carrito
    session['abrir_carrito'] = True
    session.modified = True
    return redirect(next_url)


@app.route('/carrito/cantidad/<int:producto_id>/<accion>', methods=['POST'])
def cambiar_cantidad_carrito(producto_id, accion):
    talle = request.form.get('talle', '')
    next_url = request.form.get('next') or url_for('ver_carrito')
    carrito = session.get('carrito', [])

    nuevo_carrito = []
    for item in carrito:
        mismo_prod = int(item.get('id', 0)) == int(producto_id)
        mismo_talle = str(item.get('talle', '')) == str(talle)
        if mismo_prod and mismo_talle:
            cant = int(item.get('cantidad', 1))
            if accion == 'sumar':
                item['cantidad'] = cant + 1
                nuevo_carrito.append(item)
            elif accion == 'restar':
                if cant - 1 > 0:
                    item['cantidad'] = cant - 1
                    nuevo_carrito.append(item)
        else:
            nuevo_carrito.append(item)

    session['carrito'] = nuevo_carrito
    session['abrir_carrito'] = True
    session.modified = True
    return redirect(next_url)


@app.route('/carrito/eliminar/<int:producto_id>', methods=['POST'])
def eliminar_del_carrito(producto_id):
    talle = request.form.get('talle', '')
    next_url = request.form.get('next') or url_for('ver_carrito')
    carrito = session.get('carrito', [])

    session['carrito'] = [
        item for item in carrito
        if not (int(item['id']) == int(producto_id) and str(item['talle']) == str(talle))
    ]
    session.modified = True
    return redirect(next_url)


@app.route('/carrito')
def ver_carrito():
    carrito = session.get('carrito', [])
    total = sum(float(item['precio']) * int(item['cantidad']) for item in carrito)
    return render_template('carrito.html', carrito=carrito, total=total)


if __name__ == '__main__':
    app.run(debug=True)