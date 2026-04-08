import { useState, useEffect } from 'react';
import axios from 'axios';
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts';
import { Heart, Activity, Thermometer } from 'lucide-react';

const API_URL = 'http://localhost:8000/api/v1/telemetry/latest';

export default function Telemetry() {
  const [isLive, setIsLive] = useState(false);
  const [vitals, setVitals] = useState({ heart_rate: 0, spo2: 0, temperature: 0 });
  const [history, setHistory] = useState([]);

  useEffect(() => {
    const fetchVitals = async () => {
      try {
        // Strict 1000ms timeout prevents "Zombie" UI states
        const response = await axios.get(API_URL, { timeout: 1000 });
        const data = response.data;
        
        setIsLive(true);
        setVitals(data);
        
        // Only add to graph if we have real timestamps from the backend
        if (data.timestamp > 0) {
            const timeString = new Date(data.timestamp).toLocaleTimeString([], { hour12: false });
            const chartData = { time: timeString, hr: data.heart_rate };
            setHistory(prev => [...prev.slice(-19), chartData]); // Keep last 20 points
        }
      } catch (error) {
        setIsLive(false);
      }
    };

    const interval = setInterval(fetchVitals, 1000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div className="max-w-6xl mx-auto space-y-6 animate-in fade-in duration-500">
      
      {/* Header & Status */}
      <div className="flex justify-between items-center mb-8">
        <div>
          <h2 className="text-3xl font-bold text-white">Live Telemetry</h2>
          <p className="text-slate-400 mt-1">Monitoring Edge Node: ICU-BED-01</p>
        </div>
        <div className={`px-4 py-2 rounded-full font-bold text-sm flex items-center gap-2 shadow-sm ${
          isLive ? 'bg-emerald-500/10 text-emerald-400 border border-emerald-500/30' 
                 : 'bg-red-500/10 text-red-400 border border-red-500/30'
        }`}>
          <div className={`w-2.5 h-2.5 rounded-full ${isLive ? 'bg-emerald-400 animate-pulse' : 'bg-red-500'}`}></div>
          {isLive ? 'SYSTEM LIVE' : 'OFFLINE - CHECK HARDWARE'}
        </div>
      </div>

      {/* Vitals Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <Card title="Heart Rate" value={vitals.heart_rate || 0} unit="BPM" icon={Heart} color="text-rose-500" />
        <Card title="Blood Oxygen" value={vitals.spo2 || 0} unit="%" icon={Activity} color="text-cyan-400" />
        <Card title="Core Temp" value={Number(vitals.temperature || 0).toFixed(1)} unit="°C" icon={Thermometer} color="text-amber-400" />
      </div>

      {/* Live Graph Container */}
      <div className="bg-slate-800 p-6 rounded-xl border border-slate-700 mt-8 shadow-lg">
        <h3 className="text-lg font-semibold mb-6 text-slate-300">Continuous Heart Rate (ECG)</h3>
        <div className="h-80 w-full">
          <ResponsiveContainer width="100%" height="100%">
            <LineChart data={history}>
              <CartesianGrid strokeDasharray="3 3" stroke="#334155" vertical={false} />
              <XAxis dataKey="time" stroke="#94a3b8" tick={{fontSize: 12}} />
              <YAxis domain={['dataMin - 10', 'dataMax + 10']} stroke="#94a3b8" />
              <Tooltip 
                contentStyle={{ backgroundColor: '#0f172a', border: '1px solid #334155', borderRadius: '8px' }}
                itemStyle={{ color: '#10b981' }}
              />
              <Line 
                type="monotone" 
                dataKey="hr" 
                stroke="#10b981" 
                strokeWidth={3} 
                dot={false} 
                isAnimationActive={false} // Removes lag for real-time data
              />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>
      
    </div>
  );
}

// Helper component for the clean vital cards
function Card({ title, value, unit, icon: Icon, color }) {
  return (
    <div className="bg-slate-800 p-6 rounded-xl border border-slate-700 flex flex-col shadow-lg">
      <div className="flex items-center justify-between mb-4 text-slate-400">
        <span className="font-semibold text-lg">{title}</span>
        <Icon size={24} className={color} />
      </div>
      <div className="flex items-baseline gap-2 mt-auto">
        <span className={`text-6xl font-bold ${value === 0 ? 'text-slate-600' : 'text-white'}`}>{value}</span>
        <span className="text-xl text-slate-500 font-medium">{unit}</span>
      </div>
    </div>
  );
}
