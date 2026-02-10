
import { useEffect, useState } from "react";

import { fetchDashboardMetrics, fetchFraudTrend } from "../api/predictApi";
import FraudTrendChart from "../components/FraudTrendChart";

export default function Dashboard() {
  const [metrics, setMetrics] = useState(null);
  const [error, setError] = useState(null);
  const [trendData, setTrendData] = useState([]);
  console.log("TREND DATA:", trendData);


  useEffect(() => {
    fetchDashboardMetrics()
      .then(setMetrics)
      .catch((err) => setError(err.message));

      fetchFraudTrend()
    .then(setTrendData)
    .catch(() => {});
  }, []);

  if (error) {
    return <p className="text-red-400">Error: {error}</p>;
  }

  if (!metrics) {
    return <p className="text-slate-400">Loading dashboard...</p>;
  }

  return (
    <div className="space-y-6">
      <div className="bg-[#111827] border border-slate-800 rounded-xl p-4">
      <p className="text-slate-400 mb-2">Fraud Risk Over Time</p>
     <FraudTrendChart data={trendData} />
     </div>

      {/* Stat Cards */}
      <div className="grid grid-cols-4 gap-4">
        <StatCard
          title="Total Transactions"
          value={metrics.total_transactions}
        />
        <StatCard
          title="Blocked"
          value={metrics.blocked}
          color="text-red-400"
        />
        <StatCard
          title="OTP Required"
          value={metrics.otp_required}
          color="text-yellow-400"
        />
        <StatCard
          title="Allowed"
          value={metrics.allowed}
          color="text-green-400"
        />
      </div>

      {/* Placeholder for future chart */}
      {/* <div className="bg-[#111827] border border-slate-800 rounded-xl p-4 h-64 flex items-center justify-center">
        <p className="text-slate-400">
          Fraud trend chart (next step)
        </p>
      </div> */}
    </div>
  );
}

function StatCard({ title, value, color = "text-blue-400" }) {
  return (
    <div className="bg-[#111827] border border-slate-800 rounded-xl p-4">
      <p className="text-slate-400 text-sm">{title}</p>
      <p className={`text-2xl font-semibold ${color}`}>
        {value}
      </p>
    </div>
  );
}

