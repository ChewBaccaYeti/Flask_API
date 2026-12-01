from configs.config import app, db
from flask import render_template
from routes.customers import customers_bp
from routes.employees import employees_bp
from routes.products import products_bp
from routes.transactions import transactions_bp

app.register_blueprint(customers_bp)
app.register_blueprint(employees_bp)
app.register_blueprint(products_bp)
app.register_blueprint(transactions_bp)


@app.route("/")
def home():
    return render_template("header.html", username="Venedykt")


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
