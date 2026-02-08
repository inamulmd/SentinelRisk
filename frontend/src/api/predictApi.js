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