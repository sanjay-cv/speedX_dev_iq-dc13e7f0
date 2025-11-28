import { render, screen } from '@testing-library/react'
import Dashboard from '../components/Dashboard'

test('renders dashboard headings', () => {
  render(<Dashboard />)
  expect(screen.getByText(/SalesIQ Dashboard/)).toBeInTheDocument()
  expect(screen.getByText(/Pipeline Status/)).toBeInTheDocument()
  expect(screen.getByText(/Active Exceptions/)).toBeInTheDocument()
  expect(screen.getByText(/Compliance Incidents/)).toBeInTheDocument()
})
