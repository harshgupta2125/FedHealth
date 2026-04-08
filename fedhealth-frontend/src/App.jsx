import { BrowserRouter as Router, Routes, Route, Navigate } from 'react-router-dom';
import Sidebar from './components/Sidebar';
import Telemetry from './views/Telemetry';
import EdgeNodes from './views/EdgeNodes';
import FLOrchestrator from './views/FLOrchestrator';

export default function App() {
  return (
    <Router>
      <div className="flex h-screen bg-slate-900 text-slate-100 overflow-hidden font-sans">
        <Sidebar />
        
        <main className="flex-1 overflow-y-auto p-10">
          <Routes>
            <Route path="/" element={<Navigate to="/telemetry" replace />} />
            <Route path="/telemetry" element={<Telemetry />} />
            <Route path="/nodes" element={<EdgeNodes />} />
            <Route path="/fl-status" element={<FLOrchestrator />} />
          </Routes>
        </main>
      </div>
    </Router>
  );
}
