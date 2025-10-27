from flask import Flask, render_template,url_for,request,redirect

app = Flask(__name__)


@app.route('/')
def landingpage():
    return render_template('landingpage.html')

@app.route('/index.html')
def index():
    return render_template('index.html')

@app.route('/home.html')
def home():
    return render_template('home.html')

@app.route('/sign.html')
def sign():
    return render_template('sign.html')

@app.route('/login.html')
def login():
    return render_template('login.html')


@app.route('/shop.html')
def shop():
    return render_template('shop.html')

@app.route('/contact.html')
def contact():

    return render_template('contact.html')

@app.route('/about.html')
def about():
    return render_template('about.html')

@app.route("/buy")
def buy():
    name = request.args.get("name")
    price = request.args.get("price")
    image = request.args.get("image")
    return render_template("buy.html", product_name=name, price=price, image=image)

@app.route('/checkout', methods=['POST'])
def checkout():

    return render_template('checkout.html')



if __name__ == '__main__':
    app.run(debug=True)
    app.run(debug=True)