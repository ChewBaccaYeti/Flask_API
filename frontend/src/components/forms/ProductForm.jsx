import { useState } from 'react'

const ProductForm = ({ existingProduct = {}, updateCallback }) => {

    const [product_name, setProduct_name] = useState(existingProduct.product_name || "")
    const [product_price, setProduct_price] = useState(existingProduct.product_price || "")

    const updating = Object.entries(existingProduct).length !== 0

    const onSubmit = async (e) => {
        e.preventDefault()

        const data = {
            product_name,
            product_price,
        }
        const URL = "http://127.0.0.1:5000/" + (updating ? `update_product/${existingProduct.product_id}` : "create_product")
        const options = {
            method: updating ? "PATCH" : "POST",
            headers: {
                "Content-type": "application/json"
            },
            body: JSON.stringify(data)
        }
        const response = await fetch(URL, options)
        if (response.status !== 201 && response.status !== 200) {
            const message = await response.json()
            alert(message)
        } else {
            updateCallback()
            alert("Success")
        }
    };

    return (
        <form>
            <div>
                <label htmlFor="product_name">Product Name:</label>
                <input
                    type="text"
                    id="product_name"
                    value={product_name}
                    onChange={(e) => setProduct_name(e.target.value)}
                />
            </div>
            <div>
                <label htmlFor="product_name">Product Price:</label>
                <input
                    type="text"
                    id="product_price"
                    value={product_price}
                    onChange={(e) => setProduct_price(e.target.value)}
                />
            </div>
            <button type="submit" onClick={onSubmit}>{updating ? "Update" : "Create"}</button>
        </form>
    );
};

export default ProductForm