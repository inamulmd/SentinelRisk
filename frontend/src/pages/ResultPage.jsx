import { useLocation } from "react-router-dom";

function ResultPage() {
  const location = useLocation();
  const result = location.state?.result;

  if (!result) {
    return <p>No result found</p>;
  }

  return (
    <div className="max-w-lg">
    <div className="bg-[#111827] border border-slate-800 rounded-xl p-6">
      <h2 className="text-xl font-semibold mb-4">Transaction Result</h2>

      <p><b>Decision:</b> {result.decision}</p>
      <p><b>Risk Level:</b> {result.risk_level}</p>
      <p><b>Fraud Probability:</b> {result.fraud_probability}</p>
    </div>
  </div>
);
}

export default ResultPage;
