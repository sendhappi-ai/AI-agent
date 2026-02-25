import { useState } from 'react'

export const ModeToggle = () => {
  const [mode, setMode] = useState('ask')
  return (
    <div>
      <h3>Mode</h3>
      <select value={mode} onChange={(e) => setMode(e.target.value)}>
        <option value="observe">Observe</option>
        <option value="ask">Ask Permission</option>
        <option value="autonomous">Autonomous</option>
      </select>
      <p>Current mode: {mode}</p>
    </div>
  )
}
