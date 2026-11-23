// import React from "react"

export default function ProductList({ products, updateProduct, updateCallback }) {
    const onDelete = async (product_id) => {
        try {
            const options = {
                method: "DELETE"
            }
            const response = await fetch(`http://127.0.0.1:5000/delete_product/${product_id}`, options)
            if (response.status === 200) {
                updateCallback()
            } else {
                console.error("Failed to delete")
            }
        } catch (error) {
            alert(error)
            console.error("Deletion error:", error)
        }
    }

    return (
        <div>
            <h2>Products</h2>
            <table>
                <thead>
                    <tr>
                        <th>Name</th>
                        <th>Price</th>
                    </tr>
                </thead>
                <tbody>
                    {products?.map((product) => (
                        <tr key={product.product_id}>
                            <td>{product.product_name}</td>
                            <td>{product.product_price}</td>
                            <td>
                                <button onClick={() => updateProduct(product)}>Update</button>
                                <button onClick={() => onDelete(product.product_id)}>Delete</button>
                            </td>
                        </tr>
                    ))}
                </tbody>
            </table>
        </div>
    )
}