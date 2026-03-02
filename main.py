# Importación
from flask import Flask, render_template, request, redirect, session
# Conexión de la biblioteca de bases de datos
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
# Establecer la clave secreta para la sesión.
app.secret_key = 'my_top_secret_123'
# Estableciendo conexión SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///diary.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# Creando la DB
db = SQLAlchemy(app)
# Creando la tabla

class Card(db.Model):
    # Estableciendo los campos de entrada
    # id
    id = db.Column(db.Integer, primary_key=True)
    # título
    title = db.Column(db.String(100), nullable=False)
    # Descripción
    subtitle = db.Column(db.String(300), nullable=False)
    # Texto
    text = db.Column(db.Text, nullable=False)
    # El correo electrónico del propietario de la tarjeta.
    user_email = db.Column(db.String(100), nullable=False)

    # Objeto de salida y su ID
    def __repr__(self):
        return f'<Card {self.id}>'
    

# Tarea #1. Crear la tabla de usuarios
class User(db.Model):
    # Creating the columns
    # id
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    email= db.Column(db.String (100), nullable=False)
    password= db.Column(db.String (20), nullable= False)


# Lanzamiento de la página de contenido
@app.route('/', methods=['GET','POST'])
def login():
    error = ''
    if request.method == 'POST':
        form_login = request.form['email']
        form_password = request.form['password']

        user = User.query.filter_by(email=form_login, password=form_password).first()

        if user:
            session['email'] = form_login
            return redirect('/index')
        else:
            error = "Correo o contraseña incorrectos"

        return render_template('login.html', error=error)
            
        # Tarea #2. Implementar la verificación de usuario

        

     
    else:
        return render_template('login.html')



@app.route('/reg', methods=['GET','POST'])
def reg():
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        
        # Tarea #3. Implementar grabación de usuarios
        email = request.form.get("email")
        password = request.form.get("password")

        user = User(email=email, password=password)

        db.session.add(user)
        db.session.commit()

        
        return redirect('/')
    
    else:    
        return render_template('registration.html')


# Iniciar página de contenido
@app.route('/index')
def index():
    # Tarea # 4. Asegúrese de que el usuario solo vea sus propias tarjetas
    if 'email' not in session:
        return redirect('/')

    cards = Card.query.filter_by(
        user_email=session['email']
    ).order_by(Card.id).all()
    
    return render_template('index.html', cards=cards)

# Lanzando la página de la tarjeta
@app.route('/card/<int:id>')
def card(id):
    if 'email' not in session:
        return redirect('/')

    card = Card.query.filter_by(
        id=id,
        user_email=session['email']
    ).first()

    return render_template('card.html', card=card)

# Iniciando la página de creación de tarjetas
@app.route('/create')
def create():
    if 'email' not in session:
        return redirect('/')

    if request.method == 'POST':
        title = request.form['title']
        subtitle = request.form['subtitle']
        text = request.form['text']

        card = Card(
            title=title,
            subtitle=subtitle,
            text=text,
            user_email=session['email']
        )

        db.session.add(card)
        db.session.commit()

        return redirect('/index')
    return render_template('create_card.html')

# la forma de la tarjeta
@app.route('/form_create', methods=['GET','POST'])
def form_create():
    if request.method == 'POST':
        title =  request.form['title']
        subtitle =  request.form['subtitle']
        text =  request.form['text']

        # Tarea # 4. Hacer que la creación de la tarjeta se realice en nombre del usuario
        card = Card(title=title, subtitle=subtitle, text=text)

        db.session.add(card)
        db.session.commit()
        return redirect('/index')
    else:
        return render_template('create_card.html')

if __name__ == "__main__":
    app.run(debug=True)
