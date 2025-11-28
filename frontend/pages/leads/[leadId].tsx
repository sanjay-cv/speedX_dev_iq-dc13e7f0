import { useRouter } from 'next/router'
import { useEffect, useState } from 'react'
import axios from 'axios'

export default function LeadDetail() {
  const router = useRouter()
  const { leadId } = router.query
  const [lead, setLead] = useState<any>(null)
  const [error, setError] = useState('')
  const [qualifying, setQualifying] = useState(false)

  useEffect(() => {
    if (!leadId) return
    const base = process.env.API_BASE_URL || 'http://localhost:8000/api'
    axios.get(`${base}/leads/${leadId}`)
      .then(res => setLead(res.data))
      .catch(() => setError('Lead not found'))
  }, [leadId])

  const handleQualify = async () => {
    setQualifying(true)
    const base = process.env.API_BASE_URL || 'http://localhost:8000/api'
    await axios.post(`${base}/leads/${leadId}/qualify`)
    const res = await axios.get(`${base}/leads/${leadId}`)
    setLead(res.data)
    setQualifying(false)
  }

  if (error) return <div>{error}</div>
  if (!lead) return <div>Loading...</div>

  return (
    <div style={{padding: 24}}>
      <h1>Lead Detail</h1>
      <div><b>Lead ID:</b> {lead.leadId}</div>
      <div><b>Status:</b> {lead.status}</div>
      <div><b>Source:</b> {lead.source}</div>
      <div><b>Account:</b> {lead.accountId}</div>
      <div><b>Contact:</b> {lead.contact?.name} ({lead.contact?.email})</div>
      <div><b>Created At:</b> {lead.createdAt}</div>
      <button onClick={handleQualify} disabled={qualifying || lead.status === 'Qualified'}>
        {lead.status === 'Qualified' ? 'Qualified' : qualifying ? 'Qualifying...' : 'Qualify Lead'}
      </button>
    </div>
  )
}
