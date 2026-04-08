import { useState, useEffect } from 'react';
import axios from 'axios';
import { Server, Wifi, RefreshCcw, WifiOff } from 'lucide-react';

export default function EdgeNodes() {
  const [data, setData] = useState({ active_count: 0, nodes: [] });

  useEffect(() => {
    axios.get('http://localhost:8000/api/v1/nodes')
      .then(res => setData(res.data))
      .catch(console.error);
  }, []);

  return (
    <div className="max-w-6xl mx-auto space-y-6 animate-in fade-in duration-500">
      <div className="flex justify-between items-end mb-8">
        <div>
          <h2 className="text-3xl font-bold text-white">Edge Node Management</h2>
          <p className="text-slate-400 mt-1">Active IoT Devices: {data.active_count}</p>
        </div>
        <button className="flex items-center gap-2 px-4 py-2 bg-emerald-600 hover:bg-emerald-500 text-white rounded-lg transition-colors text-sm font-medium">
          <RefreshCcw size={16} />
          Scan Network
        </button>
      </div>

      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
        {data.nodes.map((node) => (
          <div key={node.node_id} className="bg-slate-800 rounded-xl border border-slate-700 p-6">
            <div className="flex justify-between items-start mb-4">
              <div className="flex items-center gap-3">
                <div className={`p-2 rounded-lg ${node.status === 'ONLINE' ? 'bg-emerald-500/20 text-emerald-400' : node.status === 'TRAINING_ML' ? 'bg-indigo-500/20 text-indigo-400' : 'bg-red-500/20 text-red-400'}`}>
                  {node.status === 'OFFLINE' ? <WifiOff size={20} /> : <Server size={20} />}
                </div>
                <h3 className="font-bold text-white text-lg">{node.node_id}</h3>
              </div>
              <span className={`text-xs px-2 py-1 rounded-full border ${
                node.status === 'ONLINE' ? 'border-emerald-500/30 text-emerald-400 bg-emerald-500/10' :
                node.status === 'TRAINING_ML' ? 'border-indigo-500/30 text-indigo-400 bg-indigo-500/10' :
                'border-red-500/30 text-red-400 bg-red-500/10'
              }`}>
                {node.status}
              </span>
            </div>
            
            <div className="space-y-2 mt-6">
              <div className="flex justify-between text-sm">
                <span className="text-slate-400">Firmware</span>
                <span className="text-slate-200 font-mono">{node.firmware_version}</span>
              </div>
              <div className="flex justify-between text-sm">
                <span className="text-slate-400">Uptime</span>
                <span className="text-slate-200">{node.uptime_hours} hrs</span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}
