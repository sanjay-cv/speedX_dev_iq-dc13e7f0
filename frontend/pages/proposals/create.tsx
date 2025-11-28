import { useState } from 'react'
import axios from 'axios'
import { useRouter } from 'next/router'

export default function CreateProposal() {
  const [form, setForm] = useState({
    opportunityId: '',
    products: [{ productId: '', quantity: 1, unitPrice: 0 }],
    terms: ''
  })
  const [error, setError] = useState('')
  const router = useRouter()

  const handleChange = (e: any) => {
    const { name, value } = e.target
    setForm({ ...form, [name]: value })
  }
  const handleProductChange = (idx: number, e: any) => {
    const { name, value } = e.target
    const products = [...form.products]
    products[idx][name] = name === 'quantity' || name === 'unitPrice' ? Number(value) : value
    setForm({ ...form, products })
  }
  const addProduct = () => {
    setForm({ ...form, products: [...form.products, { productId: '', quantity: 1, unitPrice: 0 }] })
  }
  const handleSubmit = async (e: any) => {
    e.preventDefault()
    setError('')
    try {
      const base = process.env.API_BASE_URL || 'http://localhost:8000/api'
      await axios.post(`${base}/proposals`, form)
      router.push('/proposals')
    } catch (err: any) {
      setError(err.response?.data?.error || 'Error submitting proposal')
    }
  }
  return (
    <div style={{padding: 24}}>
      <h1>Create Proposal</h1>
      <form onSubmit={handleSubmit} style={{maxWidth: 400}}>
        <div>
          <label>Opportunity ID</label><br/>
          <input name="opportunityId" value={form.opportunityId} onChange={handleChange} required />
        </div>
        <div>
          <label>Products</label>
          {form.products.map((prod, idx) => (
            <div key={idx} style={{border: '1px solid #ccc', padding: 8, marginBottom: 8}}>
              <input name="productId" placeholder="Product ID" value={prod.productId} onChange={e => handleProductChange(idx, e)} required />
              <input name="quantity" type="number" min={1} value={prod.quantity} onChange={e => handleProductChange(idx, e)} required />
              <input name="unitPrice" type="number" min={0} value={prod.unitPrice} onChange={e => handleProductChange(idx, e)} required />
            </div>
          ))}
          <button type="button" onClick={addProduct}>Add Product</button>
        </div>
        <div>
          <label>Terms</label><br/>
          <textarea name="terms" value={form.terms} onChange={handleChange} />
        </div>
        {error && <div style={{color:'red'}}>{error}</div>}
        <button type="submit">Submit</button>
      </form>
    </div>
  )
}
