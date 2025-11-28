import { useEffect, useState } from 'react'
import axios from 'axios'

export default function Exceptions() {
  const [exceptions, setExceptions] = useState([])
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    async function fetchExceptions() {
      setLoading(true)
      const base = process.env.API_BASE_URL || 'http://localhost:8000/api'
      const res = await axios.get(`${base}/exceptions`)
      setExceptions(res.data)
      setLoading(false)
    }
    fetchExceptions()
  }, [])

  if (loading) return <div>Loading...</div>

  return (
    <div style={{padding: 24}}>
      <h1>Exceptions</h1>
      <table border={1} cellPadding={8} style={{marginTop: 16}}>
        <thead>
          <tr>
            <th>Exception ID</th>
            <th>Type</th>
            <th>Description</th>
            <th>Detected At</th>
            <th>Status</th>
          </tr>
        </thead>
        <tbody>
          {exceptions.map((e:any) => (
            <tr key={e.exceptionId}>
              <td>{e.exceptionId}</td>
              <td>{e.type}</td>
              <td>{e.description}</td>
              <td>{e.detectedAt}</td>
              <td>{e.status}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}
