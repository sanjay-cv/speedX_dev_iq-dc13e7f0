import { useState } from 'react'
import axios from 'axios'
import { useRouter } from 'next/router'

export default function CaptureLead() {
  const [form, setForm] = useState({
    source: '',
    accountId: '',
    contact: { name: '', email: '' },
    data: {},
    attachments: [] as string[],
  })
  const [error, setError] = useState('')
  const router = useRouter()

  const handleChange = (e: any) => {
    const { name, value } = e.target
    if (name.startsWith('contact.')) {
      setForm({ ...form, contact: { ...form.contact, [name.split('.')[1]]: value } })
    } else {
      setForm({ ...form, [name]: value })
    }
  }

  const handleSubmit = async (e: any) => {
    e.preventDefault()
    setError('')
    try {
      const base = process.env.API_BASE_URL || 'http://localhost:8000/api'
      await axios.post(`${base}/leads`, form)
      router.push('/leads')
    } catch (err: any) {
      setError(err.response?.data?.error || 'Error submitting lead')
    }
  }

  return (
    <div style={{padding: 24}}>
      <h1>Capture Lead</h1>
      <form onSubmit={handleSubmit} style={{maxWidth: 400}}>
        <div>
          <label>Source</label><br/>
          <select name="source" value={form.source} onChange={handleChange} required>
            <option value="">Select</option>
            <option value="webform">Web Form</option>
            <option value="email">Email</option>
            <option value="call">Call</option>
          </select>
        </div>
        <div>
          <label>Account ID</label><br/>
          <input name="accountId" value={form.accountId} onChange={handleChange} required />
        </div>
        <div>
          <label>Contact Name</label><br/>
          <input name="contact.name" value={form.contact.name} onChange={handleChange} required />
        </div>
        <div>
          <label>Contact Email</label><br/>
          <input name="contact.email" value={form.contact.email} onChange={handleChange} required />
        </div>
        {error && <div style={{color:'red'}}>{error}</div>}
        <button type="submit">Submit</button>
      </form>
    </div>
  )
}
