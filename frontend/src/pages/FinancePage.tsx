import { useEffect, useState } from 'react'
import api from '../services/api'

export const FinancePage = () => {
  const [summary, setSummary] = useState<any>()

  useEffect(() => {
    api.get('/finance/monthly-summary').then((res) => setSummary(res.data)).catch(() => setSummary(undefined))
  }, [])

  return (
    <section>
      <h2>Financial Dashboard</h2>
      <pre>{JSON.stringify(summary || { message: 'No data yet' }, null, 2)}</pre>
    </section>
  )
}
