import {
  AreaChart,
  Area,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
  CartesianGrid,
} from "recharts";

export default function FraudTrendChart({ data }) {
  return (
    <ResponsiveContainer width="100%" height={260}>
      <AreaChart
        data={data}
        margin={{ top: 10, right: 30, left: 0, bottom: 0 }}
      >
        {/* Subtle grid */}
        <CartesianGrid
          stroke="#1e293b"
          strokeDasharray="3 3"
          vertical={false}
        />

        <XAxis
          dataKey="date"
          stroke="#94a3b8"
          tick={{ fill: "#94a3b8", fontSize: 12 }}
        />
        <YAxis
          stroke="#94a3b8"
          tick={{ fill: "#94a3b8", fontSize: 12 }}
        />

        {/* Dark tooltip */}
        <Tooltip
          contentStyle={{
            backgroundColor: "#020617",
            border: "1px solid #1e293b",
            borderRadius: "8px",
            color: "#e5e7eb",
          }}
          labelStyle={{ color: "#94a3b8" }}
        />

        <Area
          type="monotone"
          dataKey="blocked"
          stackId="1"
          stroke="#ef4444"
          fill="#ef4444"
          fillOpacity={0.8}
        />
        <Area
          type="monotone"
          dataKey="otp"
          stackId="1"
          stroke="#eab308"
          fill="#eab308"
          fillOpacity={0.8}
        />
        <Area
          type="monotone"
          dataKey="allowed"
          stackId="1"
          stroke="#22c55e"
          fill="#22c55e"
          fillOpacity={0.8}
        />
      </AreaChart>
    </ResponsiveContainer>
  );
}
