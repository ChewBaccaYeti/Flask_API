from flask import jsonify, render_template, request

from configs.config import app, db
from models.Product import Product


@app.route("/")
def home():
    return render_template("header.html", username="Venedykt")


@app.route("/products", methods=["GET"])
def get_products():
    products = Product.query.all()
    json_products = list(map(lambda x: x.to_json(), products))
    return jsonify({"products": json_products}), 200
    # return jsonify([product.to_json() for product in products]) # same logic as above


@app.route("/create_product", methods=["POST"])
def create_product():
    data = request.get_json()

    product_name = data["product_name"]
    product_price = data["product_price"]
    if not product_name or not product_price:
        return (jsonify({"message": "*NO PRODUCT DATA PROVIDED*"}), 400)

    new_product = Product(
        product_name=product_name,
        product_price=product_price,
    )
    try:
        db.session.add(new_product)
        db.session.commit()
    except Exception as err:
        return jsonify({"message": str(err)}), 400

    return jsonify({"message": "*NEW PRODUCT CREATED*"}, new_product.to_json()), 201


@app.route("/update_product/<int:product_id>", methods=["PATCH"])
def update_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        return {"message": "*PRODUCT NOT FOUND*"}

    data = request.get_json()
    product.product_name = data.get("product_name", product.product_name)
    product.product_price = data.get("product_price", product.product_price)

    db.session.commit()

    return jsonify({"message": "*PRODUCT CHANGED*"}), 201


@app.route("/delete_product/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    product = Product.query.get(product_id)

    if not product:
        return {"message": "*PRODUCT NOT FOUND*"}

    db.session.delete(product)
    db.session.commit()

    return jsonify({"message": "*PRODUCT DELETED*"}), 200


if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
