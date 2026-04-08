import { useState, useEffect } from 'react';
import axios from 'axios';
import { Terminal, Shield, Cpu, Network } from 'lucide-react';

export default function FLOrchestrator() {
  const [status, setStatus] = useState({});
  const [logs, setLogs] = useState(["[SYSTEM] Connecting to FL Aggregator..."]);

  useEffect(() => {
    // Fetch Status
    axios.get('http://localhost:8000/api/v1/fl/status')
      .then(res => setStatus(res.data))
      .catch(console.error);

    // Poll for Terminal Logs every 3 seconds
    const interval = setInterval(() => {
      axios.get('http://localhost:8000/api/v1/fl/logs')
        .then(res => {
          if (res.data.logs) {
            setLogs(prev => [...prev.slice(-15), ...res.data.logs]); // Keep last 15 lines
          }
        }).catch(console.error);
    }, 3000);

    return () => clearInterval(interval);
  }, []);

  return (
    <div className="max-w-6xl mx-auto space-y-6 animate-in fade-in duration-500">
      <div className="mb-8">
        <h2 className="text-3xl font-bold text-white">Federated Learning Orchestrator</h2>
        <p className="text-slate-400 mt-1">Global Model Aggregation & Security Status</p>
      </div>

      {/* FL Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8">
        <StatCard title="Global FL Round" value={status.global_round || "--"} icon={Network} color="text-indigo-400" />
        <StatCard title="Global Model Accuracy" value={status.global_model_accuracy || "--"} icon={Shield} color="text-emerald-400" />
        <StatCard title="Encrypted Parameters" value={(status.total_encrypted_parameters || 0).toLocaleString()} icon={Cpu} color="text-purple-400" />
      </div>

      {/* Hacker-Style Terminal */}
      <div className="bg-[#0a0a0a] rounded-xl border border-slate-700 shadow-2xl overflow-hidden font-mono">
        <div className="bg-slate-800 px-4 py-2 border-b border-slate-700 flex items-center gap-2">
          <Terminal size={16} className="text-slate-400" />
          <span className="text-xs text-slate-400">flwr_aggregator.sh</span>
        </div>
        <div className="p-6 h-80 overflow-y-auto flex flex-col justify-end">
          {logs.map((log, i) => (
            <div key={i} className="text-sm mb-1 flex items-start gap-3">
              <span className="text-slate-600 select-none">{`>`}</span>
              <span className={log.includes('Success') || log.includes('improved') ? 'text-emerald-400' : 'text-slate-300'}>
                {log}
              </span>
            </div>
          ))}
          <div className="text-emerald-500 animate-pulse mt-2">_</div>
        </div>
      </div>
    </div>
  );
}

function StatCard({ title, value, icon: Icon, color }) {
  return (
    <div className="bg-slate-800 p-6 rounded-xl border border-slate-700 flex items-center justify-between">
      <div>
        <p className="text-sm font-medium text-slate-400 mb-1">{title}</p>
        <p className={`text-3xl font-bold ${color}`}>{value}</p>
      </div>
      <div className={`p-3 rounded-lg bg-slate-900/50 ${color}`}>
        <Icon size={24} />
      </div>
    </div>
  );
}
