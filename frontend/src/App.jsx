import { useState, useEffect } from 'react'
import './App.css'
import ProductList from './components/ProductList'
import ProductForm from './components/forms/ProductForm';

function App() {
  const [products, setProducts] = useState([]);
  const [isModalOpen, setModalOpen] = useState(false)
  const [currentProduct, setCurrentProduct] = useState({})

  const fetchProducts = async () => {
    const response = await fetch("http://127.0.0.1:5000/products")
    const data = await response.json()
    return data.products
  };

  useEffect(() => {
    fetchProducts().then((products) => {
      setProducts(products)
      console.log(products)
    })
  }, [])

  const closeModal = () => {
    setModalOpen(false)
    setCurrentProduct({})
  }

  const openModal = () => {
    if (!isModalOpen) setModalOpen(true)
  }

  const openEditModal = (product) => {
    if (isModalOpen) return
    setCurrentProduct(product)
    setModalOpen(true)
  }

  const onUpdate = () => {
    closeModal()
    fetchProducts()
  }

  return (
    <>
      <ProductList products={products} updateProduct={openEditModal} updateCallback={onUpdate} />
      <button onClick={openModal}>Create New Contact</button>
      {
        isModalOpen && <div className="modal">
          <div className="modal-content">
            <button className="close" onClick={closeModal}>&times;</button>
            <ProductForm existingProduct={currentProduct} updateCallback={onUpdate} />
          </div>
        </div>
      }
    </>
  )
}

export default App
