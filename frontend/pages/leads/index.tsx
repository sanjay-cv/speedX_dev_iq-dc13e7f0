import { useEffect, useState } from 'react'
import axios from 'axios'
import Link from 'next/link'

export default function Leads() {
  const [leads, setLeads] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function fetchLeads() {
      setLoading(true)
      const base = process.env.API_BASE_URL || 'http://localhost:8000/api'
      const res = await axios.get(`${base}/leads`)
      setLeads(res.data)
      setLoading(false)
    }
    fetchLeads()
  }, [])

  if (loading) return <div>Loading...</div>

  return (
    <div style={{padding: 24}}>
      <h1>Leads</h1>
      <Link href="/leads/capture"><button>Capture Lead</button></Link>
      <table border={1} cellPadding={8} style={{marginTop: 16}}>
        <thead>
          <tr>
            <th>Lead ID</th>
            <th>Source</th>
            <th>Status</th>
            <th>Account</th>
            <th>Created At</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {leads.map((l:any) => (
            <tr key={l.leadId}>
              <td>{l.leadId}</td>
              <td>{l.source}</td>
              <td>{l.status}</td>
              <td>{l.accountId}</td>
              <td>{l.createdAt}</td>
              <td><Link href={`/leads/${l.leadId}`}><a>View</a></Link></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
