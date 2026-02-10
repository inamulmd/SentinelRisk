const API_BASE = import.meta.env.VITE_API_BASE_URL;

export async function sendTransaction(rawTransaction) {
  const response = await fetch(`${API_BASE}/predict`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify(rawTransaction),
  });

  if (!response.ok) {
    throw new Error("Prediction API failed");
  }

  return response.json();
}



export async function verifyOtp(transaction_id, otp) {
  const response = await fetch(`${API_BASE}/otp/verify`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({
      transaction_id: transaction_id,
      otp_code: otp,
    }),
  });

  if (!response.ok) {
    throw new Error("OTP verification failed");
  }

  return response.json();
}




export async function fetchDashboardMetrics() {
  const res = await fetch(`${API_BASE}/dashboard/metrics`);
  if (!res.ok) {
    throw new Error("Failed to load dashboard metrics");
  }
  return res.json();
}


export async function fetchFraudTrend() {
  const res = await fetch(`${API_BASE}/dashboard/trend`);
  if (!res.ok) throw new Error("Failed to load fraud trend");
  return res.json();
}

