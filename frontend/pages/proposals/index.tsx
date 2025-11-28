import { useEffect, useState } from 'react'
import axios from 'axios'
import Link from 'next/link'

export default function Proposals() {
  const [proposals, setProposals] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function fetchProposals() {
      setLoading(true)
      const base = process.env.API_BASE_URL || 'http://localhost:8000/api'
      const res = await axios.get(`${base}/proposals`)
      setProposals(res.data)
      setLoading(false)
    }
    fetchProposals()
  }, [])

  if (loading) return <div>Loading...</div>

  return (
    <div style={{padding: 24}}>
      <h1>Proposals</h1>
      <Link href="/proposals/create"><button>Create Proposal</button></Link>
      <table border={1} cellPadding={8} style={{marginTop: 16}}>
        <thead>
          <tr>
            <th>Proposal ID</th>
            <th>Status</th>
            <th>Opportunity</th>
            <th>Created At</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          {proposals.map((p:any) => (
            <tr key={p.proposalId}>
              <td>{p.proposalId}</td>
              <td>{p.status}</td>
              <td>{p.opportunityId}</td>
              <td>{p.createdAt}</td>
              <td><Link href={`/proposals/${p.proposalId}`}><a>View</a></Link></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
