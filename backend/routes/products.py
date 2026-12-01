from configs.config import db
from flask import Blueprint, jsonify, request
from models.Product import Product

products_bp = Blueprint("products", __name__)


# products
@products_bp.route("/products", methods=["GET"])
def get_products():
    products = Product.query.all()
    json_products = list(map(lambda pro: pro.to_json(), products))
    return jsonify({"products": json_products}), 200
    # return jsonify([product.to_json() for product in products]) # same logic as above


@products_bp.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = Product.query.get(product_id)
    if product:
        return jsonify(product.to_json())
    else:
        return jsonify({"error": "Product not found"}), 404


@products_bp.route("/create_product", methods=["POST"])
def create_product():
    data = request.get_json()

    product_name = data.get("product_name")
    product_price = data.get("product_price")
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


@products_bp.route("/update_product/<int:product_id>", methods=["PATCH"])
def update_product(product_id):
    product = Product.query.get(product_id)
    if not product:
        return ({"message": "*PRODUCT NOT FOUND*"}), 401

    data = request.get_json()
    if product:
        product.product_name = data.get("product_name", product.product_name)
        product.product_price = data.get("product_price", product.product_price)

        db.session.commit()
        return jsonify(product.to_json())
    else:
        return jsonify({"message": "*PRODUCT CHANGED*"}), 201


@products_bp.route("/delete_product/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    product = Product.query.get(product_id)

    if not product:
        return ({"message": "*PRODUCT NOT FOUND*"}), 400

    db.session.delete(product)
    db.session.commit()

    return jsonify({"message": "*PRODUCT DELETED*"}), 200
