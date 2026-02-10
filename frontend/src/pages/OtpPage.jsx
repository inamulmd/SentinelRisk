import { useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";
import { verifyOtp } from "../api/predictApi";

function OtpPage() {
  const location = useLocation();
  const navigate = useNavigate();

  const transactionId = location.state?.transaction_id;
  const [otp, setOtp] = useState("");

  if (!transactionId) {
    return <p>No transaction found for OTP verification.</p>;
  }

  const handleVerify = async () => {
    if (!otp) {
      alert("Please enter OTP");
      return;
    }

    try {
      const result = await verifyOtp(transactionId, otp);
      console.log("OTP verify response:", result);

      alert("OTP verified successfully ");
      navigate("/");

    } catch (err) {
      alert("Invalid or expired OTP ");
    }
  };

  return (
     <div className="max-w-sm">
    <div className="bg-[#111827] border border-slate-800 rounded-xl p-6">
      <h2 className="text-xl font-semibold mb-2"> OTP Verification</h2>

      <input
        value={otp}
        onChange={(e) => setOtp(e.target.value)}
        placeholder="Enter OTP"
        className="w-full bg-[#0b1220] border border-slate-700 rounded-lg p-2 mt-4"
      />

      <button
        onClick={handleVerify}
        className="w-full bg-blue-600 hover:bg-blue-500 rounded-lg py-2 mt-4"
      >
        Verify OTP
      </button>
    </div>
  </div>
  );

}

export default OtpPage;
