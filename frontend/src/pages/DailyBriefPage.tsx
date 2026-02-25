import { useEffect, useState } from 'react'
import api from '../services/api'

export const DailyBriefPage = () => {
  const [brief, setBrief] = useState<any>()

  useEffect(() => {
    api.get('/brief/daily').then((res) => setBrief(res.data)).catch(() => setBrief(undefined))
  }, [])

  if (!brief) return <p>Load daily brief after login.</p>

  return (
    <section>
      <h2>Daily Executive Brief</h2>
      <pre>{JSON.stringify(brief, null, 2)}</pre>
    </section>
  )
}
