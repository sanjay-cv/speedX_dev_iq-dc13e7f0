import { useEffect, useState } from 'react'
import axios from 'axios'
import Link from 'next/link'

export default function Dashboard() {
  const [leads, setLeads] = useState([])
  const [proposals, setProposals] = useState([])
  const [exceptions, setExceptions] = useState([])
  const [incidents, setIncidents] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function fetchData() {
      setLoading(true)
      const base = process.env.API_BASE_URL || 'http://localhost:8000/api'
      const [leadsRes, proposalsRes, excRes, incRes] = await Promise.all([
        axios.get(`${base}/leads`),
        axios.get(`${base}/proposals`),
        axios.get(`${base}/exceptions`),
        axios.get(`${base}/compliance-incidents`)
      ])
      setLeads(leadsRes.data)
      setProposals(proposalsRes.data)
      setExceptions(excRes.data)
      setIncidents(incRes.data)
      setLoading(false)
    }
    fetchData()
  }, [])

  if (loading) return <div>Loading...</div>

  return (
    <div style={{padding: 24}}>
      <h1>SalesIQ Dashboard</h1>
      <section>
        <h2>Pipeline Status</h2>
        <div style={{display: 'flex', gap: 32}}>
          <div>
            <h3>Leads</h3>
            <div>{leads.length}</div>
            <Link href="/leads"><a>View Leads</a></Link>
          </div>
          <div>
            <h3>Proposals</h3>
            <div>{proposals.length}</div>
            <Link href="/proposals"><a>View Proposals</a></Link>
          </div>
        </div>
      </section>
      <section>
        <h2>Active Exceptions</h2>
        <ul>
          {exceptions.slice(0,3).map((e:any) => (
            <li key={e.exceptionId}>{e.type}: {e.description}</li>
          ))}
        </ul>
        <Link href="/exceptions"><a>View All Exceptions</a></Link>
      </section>
      <section>
        <h2>Compliance Incidents</h2>
        <ul>
          {incidents.slice(0,3).map((i:any) => (
            <li key={i.incidentId}>{i.severity}: {i.description}</li>
          ))}
        </ul>
        <Link href="/incidents"><a>View All Incidents</a></Link>
      </section>
      <section>
        <Link href="/leads/capture"><button>Capture Lead</button></Link>
        <Link href="/proposals"><button>View Proposals</button></Link>
      </section>
    </div>
  )
}
