import { useRouter } from 'next/router'
import { useEffect, useState } from 'react'
import axios from 'axios'

export default function ProposalDetail() {
  const router = useRouter()
  const { proposalId } = router.query
  const [proposal, setProposal] = useState<any>(null)
  const [error, setError] = useState('')
  const [approving, setApproving] = useState(false)
  const [compliance, setCompliance] = useState<any>(null)

  useEffect(() => {
    if (!proposalId) return
    const base = process.env.API_BASE_URL || 'http://localhost:8000/api'
    axios.get(`${base}/proposals/${proposalId}`)
      .then(res => setProposal(res.data))
      .catch(() => setError('Proposal not found'))
    axios.get(`${base}/proposals/${proposalId}/compliance`)
      .then(res => setCompliance(res.data.data))
      .catch(() => setCompliance(null))
  }, [proposalId])

  const handleApprove = async () => {
    setApproving(true)
    const base = process.env.API_BASE_URL || 'http://localhost:8000/api'
    await axios.post(`${base}/proposals/${proposalId}/approve?approverId=u1`)
    const res = await axios.get(`${base}/proposals/${proposalId}`)
    setProposal(res.data)
    setApproving(false)
  }

  if (error) return <div>{error}</div>
  if (!proposal) return <div>Loading...</div>

  return (
    <div style={{padding: 24}}>
      <h1>Proposal Detail</h1>
      <div><b>Proposal ID:</b> {proposal.proposalId}</div>
      <div><b>Status:</b> {proposal.status}</div>
      <div><b>Opportunity:</b> {proposal.opportunityId}</div>
      <div><b>Created At:</b> {proposal.createdAt}</div>
      <div><b>Compliance Status:</b> {proposal.complianceStatus}</div>
      <div><b>Products:</b>
        <ul>
          {proposal.products?.map((p:any, i:number) => (
            <li key={i}>{p.productId} x {p.quantity} @ {p.unitPrice}</li>
          ))}
        </ul>
      </div>
      <div><b>Terms:</b> {proposal.terms}</div>
      <div><b>Compliance Report:</b> {compliance ? compliance.status : 'Checking...'}</div>
      <button onClick={handleApprove} disabled={approving || proposal.status === 'Approved'}>
        {proposal.status === 'Approved' ? 'Approved' : approving ? 'Approving...' : 'Approve Proposal'}
      </button>
    </div>
  )
}
