import { useEffect, useState } from 'react'
import axios from 'axios'

export default function Incidents() {
  const [incidents, setIncidents] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function fetchIncidents() {
      setLoading(true)
      const base = process.env.API_BASE_URL || 'http://localhost:8000/api'
      const res = await axios.get(`${base}/compliance-incidents`)
      setIncidents(res.data)
      setLoading(false)
    }
    fetchIncidents()
  }, [])

  if (loading) return <div>Loading...</div>

  return (
    <div style={{padding: 24}}>
      <h1>Compliance Incidents</h1>
      <table border={1} cellPadding={8} style={{marginTop: 16}}>
        <thead>
          <tr>
            <th>Incident ID</th>
            <th>Description</th>
            <th>Severity</th>
            <th>Detected At</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          {incidents.map((i:any) => (
            <tr key={i.incidentId}>
              <td>{i.incidentId}</td>
              <td>{i.description}</td>
              <td>{i.severity}</td>
              <td>{i.detectedAt}</td>
              <td>{i.status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
