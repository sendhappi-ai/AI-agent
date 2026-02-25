import { Link, Route, Routes } from 'react-router-dom'
import { DailyBriefPage } from './pages/DailyBriefPage'
import { FinancePage } from './pages/FinancePage'
import { ApprovalsPage } from './pages/ApprovalsPage'
import { ActivityPage } from './pages/ActivityPage'
import { LoginPage } from './pages/LoginPage'
import { ModeToggle } from './components/ModeToggle'

export default function App() {
  return (
    <div className="layout">
      <aside>
        <h1>Executive OS</h1>
        <nav>
          <Link to="/">Brief</Link>
          <Link to="/finance">Finance</Link>
          <Link to="/approvals">Approvals</Link>
          <Link to="/activity">Activity</Link>
          <Link to="/login">Login</Link>
        </nav>
        <ModeToggle />
      </aside>
      <main>
        <Routes>
          <Route path="/" element={<DailyBriefPage />} />
          <Route path="/finance" element={<FinancePage />} />
          <Route path="/approvals" element={<ApprovalsPage />} />
          <Route path="/activity" element={<ActivityPage />} />
          <Route path="/login" element={<LoginPage />} />
        </Routes>
      </main>
    </div>
  )
}
