import { NavLink } from 'react-router-dom';
import { Activity, Server, Network } from 'lucide-react';

export default function Sidebar() {
  const navItems = [
    { name: 'Live Telemetry', path: '/telemetry', icon: Activity },
    { name: 'Edge Nodes', path: '/nodes', icon: Server },
    { name: 'FL Orchestrator', path: '/fl-status', icon: Network },
  ];

  return (
    <div className="w-64 bg-slate-800 border-r border-slate-700 p-6 flex flex-col">
      <div className="mb-10">
        <h1 className="text-2xl font-bold text-emerald-400 tracking-wider">FedHealth</h1>
        <p className="text-xs text-slate-500 font-medium tracking-widest mt-1 uppercase">Enterprise ICU</p>
      </div>
      
      <nav className="flex-1 space-y-2">
        {navItems.map((item) => (
          <NavLink
            key={item.name}
            to={item.path}
            className={({ isActive }) =>
              `flex items-center gap-3 px-4 py-3 rounded-lg transition-colors font-medium ${
                isActive 
                  ? 'bg-slate-700 text-emerald-400 shadow-sm' 
                  : 'text-slate-400 hover:bg-slate-700/50 hover:text-white'
              }`
            }
          >
            <item.icon size={20} />
            <span>{item.name}</span>
          </NavLink>
        ))}
      </nav>

      <div className="mt-auto pt-6 border-t border-slate-700">
        <div className="flex items-center gap-3">
          <div className="w-8 h-8 rounded-full bg-slate-600 flex items-center justify-center text-sm font-bold text-white">
            HG
          </div>
          <div>
            <p className="text-sm font-semibold text-white">FED Hospital</p>
            <p className="text-xs text-slate-400">System Admin</p>
          </div>
        </div>
      </div>
    </div>
  );
}
