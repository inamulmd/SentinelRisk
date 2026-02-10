import { NavLink, Outlet } from "react-router-dom";

function AppLayout() {
  return (
    <div className="flex h-screen bg-[#0b1220] text-slate-200">
      {/* Sidebar */}
      <aside className="w-64 bg-[#0f172a] border-r border-slate-800 p-4">
        {/* <h1 className="text-xl font-semibold mb-6"> SentinelRisk</h1> */}
        <div className="flex items-center gap-3 mb-6">
          <img 
            src="src\layout\icons\risk.png" 
            alt="SentinelRisk Logo" 
            className="w-10 h-10 rounded-full aspect-square object-cover border border-gray-200"
          />
          <h1 className="text-xl font-semibold">SentinelRisk</h1>
        </div>

        <nav className="space-y-2 text-sm">
          <SideLink to="/">Dashboard</SideLink>
          <SideLink to="/transaction">New Transaction</SideLink>
          <SideLink to="/result">Results</SideLink>
          <SideLink to="/otp">OTP</SideLink>
        </nav>
      </aside>

      {/* Main */}
      <main className="flex-1 flex flex-col">
        <div className="h-14 border-b border-slate-800 bg-[#0b1220] flex items-center justify-between px-6">
          <input
            placeholder="Search..."
            className="bg-[#111827] border border-slate-700 rounded-lg px-3 py-1 text-sm w-64"
          />
          <div className="w-8 h-8 rounded-full bg-blue-500 flex items-center justify-center font-bold">
            <img 
            src="frontend\src\layout\icons\risk.png" 
            alt="SentinelRisk Logo" 
            className="w-12 h-9 rounded-full aspect-square object-cover border border-gray-200"
          />
          </div>
        </div>

        <div className="flex-1 p-6 overflow-y-auto">
          <Outlet />
        </div>
      </main>
    </div>
  );
}

function SideLink({ to, children }) {
  return (
    <NavLink
      to={to}
      className={({ isActive }) =>
        `block px-3 py-2 rounded ${
          isActive ? "bg-slate-800" : "hover:bg-slate-800"
        }`
      }
    >
      {children}
    </NavLink>
  );
}

export default AppLayout;
