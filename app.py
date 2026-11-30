from flask import Flask, render_template
from models import db, Producto

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tienda.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/')
def inicio():
    productos = Producto.query.all()
    por_marca = {}
    for p in productos:
        por_marca.setdefault(p.marca, []).append(p)
    return render_template('index.html', por_marca=por_marca)

if __name__ == '__main__':
    app.run(debug=True)