from flask import Flask, render_template, request, redirect, session
import sqlite3
from datetime import datetime

app = Flask(__name__)

app.secret_key = "smartmess"

# DATABASE CONNECTION

conn = sqlite3.connect('database.db', check_same_thread=False)

cur = conn.cursor()

# CREATE USERS TABLE

cur.execute('''

CREATE TABLE IF NOT EXISTS users(

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT,
    password TEXT

)

''')

# CREATE BOOKINGS TABLE

# CREATE BOOKINGS TABLE

cur.execute('''

CREATE TABLE IF NOT EXISTS bookings(

    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    breakfast TEXT,
    lunch TEXT,
    dinner TEXT,
    order_time TEXT

)

''')

conn.commit()

conn.commit()

# HOME PAGE

@app.route('/')
def home():

    return render_template('index.html')

# REGISTER PAGE

@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        cur.execute(

            "INSERT INTO users(name,email,password) VALUES(?,?,?)",

            (name, email, password)

        )

        conn.commit()

        return redirect('/login')

    return render_template('register.html')

# LOGIN PAGE

@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        cur.execute(

            "SELECT * FROM users WHERE email=? AND password=?",

            (email, password)

        )

        user = cur.fetchone()

        if user:

            session['user'] = user[1]

            return redirect('/dashboard')

    return render_template('login.html')

# DASHBOARD PAGE

@app.route('/dashboard')
def dashboard():

    if 'user' not in session:
        return redirect('/login')

    meals = [

        {
            "name": "Breakfast",
            "image": "https://plus.unsplash.com/premium_photo-1672363353897-ae5a81a1ab57?q=80&w=687&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D"
        },

        {
            "name": "Lunch",
            "image": "https://c4.wallpaperflare.com/wallpaper/559/564/946/cuisine-food-india-indian-wallpaper-preview.jpg"
        },
        {
            "name": "Dinner",
            "image": "https://images.unsplash.com/photo-1547573854-74d2a71d0826?fm=jpg&q=60&w=3000&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxzZWFyY2h8M3x8ZGlubmVyfGVufDB8fDB8fHww"
        }

    ]

    return render_template(

        'dashboard.html',

        meals=meals

    )

# FOOD MENU PAGE

@app.route('/menu/<meal>')
def menu(meal):

    if 'user' not in session:
        return redirect('/login')

    foods = []

    # BREAKFAST FOODS

    if meal == "Breakfast":

        foods = [

            {
                "name": "Masala Dosa",
                "image": "https://images.unsplash.com/photo-1668236543090-82eba5ee5976?q=80&w=1200&auto=format&fit=crop"
            },

            {
                "name": "Idli",
                "image": "https://as2.ftcdn.net/v2/jpg/14/79/11/17/1000_F_1479111731_YJY2GhNoJij8API5XAKh1RgNWDD3RYCS.jpg"
            },

            {
                "name": "Poori",
                "image": "https://as1.ftcdn.net/v2/jpg/19/25/14/04/1000_F_1925140485_H7p1gJCh7niAXMWLUjNmexK29L1twcQG.jpg"
            },

            {
                "name":"Upma",
                "image":"https://as1.ftcdn.net/v2/jpg/06/91/94/38/1000_F_691943800_CDSydeBdEk3eNMo1CPXrFn3g6N77APkz.jpg"
            },

            {
                "name":"Pongal",
                "image":"https://as1.ftcdn.net/v2/jpg/09/47/78/88/1000_F_947788861_jTKFtYXCiXJ53n8q5ReZj0KsOvCY06YK.jpg"
            },

            {
                "name": "None (Outside Food)",
                "image": "https://cdn-icons-png.flaticon.com/512/1046/1046784.png"
            }
            


        ]

    # LUNCH FOODS

    elif meal == "Lunch":

        foods = [

            {
                "name": "Veg Meals",
                "image": "https://as1.ftcdn.net/v2/jpg/06/28/10/84/1000_F_628108474_sAZSPQHeFpOCuqxwPAdqaDBtQffuPERM.jpg"
            },

            {
                "name": "Chicken Biryani",
                "image": "https://as2.ftcdn.net/v2/jpg/04/36/36/57/1000_F_436365754_z3i5Es0sFmZuLY6GZIzdiU01v9HqpGZe.jpg"
            },

            {
                "name": "Fried Rice",
                "image": "https://as2.ftcdn.net/v2/jpg/18/58/11/83/1000_F_1858118310_ar1VnTPYWdzsIscqOHdHINLLhZa6ESIf.jpg"
            },

            {
                "name":"Mushroom Fried Rice",
                "image":"https://media.istockphoto.com/id/2180205841/photo/stir-fried-rice-with-mushroom-and-tofu-directly-above-photo.jpg?s=2048x2048&w=is&k=20&c=40PLTLTzPzqsIk1PgjJ1rMdOV_4XxBX3UJ0mR4gtz58="
            },

            {
                "name":"Rajma Rice",
                "image":"https://as2.ftcdn.net/v2/jpg/19/68/96/07/1000_F_1968960757_HW2neYoRfMXfF03C94DEHBeoY31j0VTo.jpg"
            },

            {
                "name": "None (Outside Food)",
                "image": "https://cdn-icons-png.flaticon.com/512/1046/1046784.png"
            }

        ]

    # DINNER FOODS

    elif meal == "Dinner":

        foods = [

            {
                "name": "Chapati",
                "image": "https://as2.ftcdn.net/v2/jpg/02/49/87/43/1000_F_249874320_ZMxdBi2l7oNB2cna2MxmB8axlzn977fW.jpg"
            },

            {
                "name": "Parotta",
                "image": "https://as1.ftcdn.net/v2/jpg/12/26/45/10/1000_F_1226451055_mubkmvQWNwdLHPrWeTr2aG6YgDkfPqmK.jpg"
            },

            {
                "name": "Noodles",
                "image": "https://images.unsplash.com/photo-1612929633738-8fe44f7ec841?q=80&w=687&auto=format&fit=crop&ixlib=rb-4.1.0&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D"
            },

            {
                "name":"Curd Rice",
                "image":"https://media.istockphoto.com/id/1168154867/photo/indian-curd-rice-with-carrots-pomegranate-and-with-additional-tempering-of-spices-close-up-in.jpg?s=2048x2048&w=is&k=20&c=AZWLaFTzvkz6C_gKu125I6A681bMcg3WjtLOjdCPPr4="
            },

            {
                "name":"Veg Pulao",
                "image":"https://as2.ftcdn.net/v2/jpg/09/45/46/33/1000_F_945463343_SSN5TYgSKeyrMdaAhtrVnFZrGm7qXftt.jpg"
            },

            {
                "name": "None (Outside Food)",
                "image": "https://cdn-icons-png.flaticon.com/512/1046/1046784.png"
            }

        ]

    return render_template(

        'menu.html',

        meal=meal,

        foods=foods

    )

# BOOK FOOD

# BOOK FOOD

@app.route('/book', methods=['POST'])
def book():

    if 'user' not in session:
        return redirect('/login')

    food = request.form['food']

    timing = request.form['timing']

    username = session['user']

    now = datetime.now()

    current_hour = now.hour

    # ALLOW ONLY BEFORE 10 PM

    if current_hour >= 22:

        return '''

        <h1 style="text-align:center;color:red;margin-top:100px;">

        ❌ Booking Closed After 10 PM

        </h1>

        '''

    current_time = now.strftime("%d-%m-%Y %I:%M %p")

    # CHECK USER ALREADY EXISTS

    cur.execute(

        "SELECT * FROM bookings WHERE username=?",

        (username,)

    )

    existing = cur.fetchone()

    # CREATE EMPTY ROW FIRST

    if existing is None:

        cur.execute(

            '''

            INSERT INTO bookings
            (username, breakfast, lunch, dinner, order_time)

            VALUES(?,?,?,?,?)

            ''',

            (username, "", "", "", current_time)

        )

        conn.commit()

    # UPDATE BREAKFAST

    if timing == "Breakfast":

        cur.execute(

            '''

            UPDATE bookings

            SET breakfast=?, order_time=?

            WHERE username=?

            ''',

            (food, current_time, username)

        )

    # UPDATE LUNCH

    elif timing == "Lunch":

        cur.execute(

            '''

            UPDATE bookings

            SET lunch=?, order_time=?

            WHERE username=?

            ''',

            (food, current_time, username)

        )

    # UPDATE DINNER

    elif timing == "Dinner":

        cur.execute(

            '''

            UPDATE bookings

            SET dinner=?, order_time=?

            WHERE username=?

            ''',

            (food, current_time, username)

        )

    conn.commit()

    # CHECK COMPLETION

    cur.execute(

        '''

        SELECT breakfast, lunch, dinner

        FROM bookings

        WHERE username=?

        ''',

        (username,)

    )

    data = cur.fetchone()

    breakfast = data[0]
    lunch = data[1]
    dinner = data[2]

    missing = []

    if breakfast == "":
        missing.append("Breakfast")

    if lunch == "":
        missing.append("Lunch")

    if dinner == "":
        missing.append("Dinner")

    # ALL COMPLETED

    if len(missing) == 0:

        return '''

        <html>

        <head>

            <title>Booking Completed</title>

            <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
                  rel="stylesheet">

        </head>

        <body style="background:#f4f6f9;">

            <div class="container">

                <div class="text-center mt-5">

                    <div class="card shadow-lg p-5">

                        <h1 style="color:green;">

                            ✅ All Meals Submitted

                        </h1>

                        <br>

                        <a href="/booking">

                            <button class="btn btn-primary btn-lg">

                                View Booking

                            </button>

                        </a>

                    </div>

                </div>

            </div>

        </body>

        </html>

        '''

    # MISSING MEALS

    return f'''

    <html>

    <head>

        <title>Incomplete</title>

        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
              rel="stylesheet">

    </head>

    <body style="background:#f4f6f9;">

        <div class="container">

            <div class="text-center mt-5">

                <div class="card shadow-lg p-5">

                    <h1 style="color:orange;">

                        ⚠️ Meal Selection Incomplete

                    </h1>

                    <br>

                    <h3>

                        Remaining:

                    </h3>

                    <h2 style="color:red;">

                        {", ".join(missing)}

                    </h2>

                    <br>

                    <a href="/dashboard">

                        <button class="btn btn-success btn-lg">

                            Continue

                        </button>

                    </a>

                </div>

            </div>

        </div>

    </body>

    </html>

    '''

    # SHOW REMAINING

    return f'''

    <html>

    <head>

        <title>Remaining Meals</title>

        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
              rel="stylesheet">

    </head>

    <body style="background:#f4f6f9;">

        <div class="container">

            <div class="text-center mt-5">

                <div class="card shadow-lg p-5">

                    <h1 style="color:orange;">

                        ⚠️ Meal Selection Incomplete

                    </h1>

                    <br>

                    <h4>

                        Please complete:

                    </h4>

                    <br>

                    <h3 style="color:red;">

                        {", ".join(missing)}

                    </h3>

                    <br>

                    <a href="/dashboard">

                        <button class="btn btn-success btn-lg">

                            Continue Selection

                        </button>

                    </a>

                </div>

            </div>

        </div>

    </body>

    </html>

    '''

    # STORE ORDER TIME

    current_time = now.strftime("%d-%m-%Y %I:%M %p")

    # SAVE BOOKING

    cur.execute(

        "INSERT INTO bookings(username, food, timing, order_time) VALUES(?,?,?,?)",

        (session['user'], food, timing, current_time)

    )

    conn.commit()

    return '''

    <html>

    <head>

        <title>Booking Success</title>

        <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css"
              rel="stylesheet">

    </head>

    <body style="background:#f4f6f9;">

        <div class="container">

            <div class="row justify-content-center">

                <div class="col-md-8">

                    <div class="card shadow-lg mt-5 p-5 text-center">

                        <h1 style="color:green;">

                            ✅ Food Ordered Successfully

                        </h1>

                        <br>

                        <h4>

                            Tomorrow's meal booking saved successfully.

                        </h4>

                        <br>

                        <a href="/dashboard">

                            <button class="btn btn-primary btn-lg">

                                Back To Dashboard

                            </button>

                        </a>

                    </div>

                </div>

            </div>

        </div>

    </body>

    </html>

    '''

# MY BOOKINGS

@app.route('/booking')
def booking():

    if 'user' not in session:
        return redirect('/login')

    cur.execute(

        '''

        SELECT username,
               breakfast,
               lunch,
               dinner,
               order_time

        FROM bookings

        WHERE username=?

        ''',

        (session['user'],)

    )

    data = cur.fetchone()

    return render_template(

        'booking.html',

        data=data

    )

# LOGOUT

@app.route('/logout')
def logout():

    session.pop('user', None)

    return redirect('/')

# RUN PROJECT

if __name__ == '__main__':

    app.run(debug=True)