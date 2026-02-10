import { useState } from "react";
import { sendTransaction } from "../api/predictApi";
import { useNavigate } from "react-router-dom";



function TransactionPage() {
  
  const navigate = useNavigate();

  const [form, setForm] = useState({
    amount: "",
    transaction_type: "CASH_OUT",
    oldbalance_org: "",
    newbalance_org: "",
    oldbalance_dest: "",
    newbalance_dest: "",
  });

  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [email, setEmail] = useState("");

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit = async (e) => {
  e.preventDefault();

  console.log("RAW transaction data (UI state):", form);

  //Build backend-safe payload.....:::))
  const payload = {
    amount: Number(form.amount),
    transaction_type: form.transaction_type,
    oldbalance_org: Number(form.oldbalance_org),
    newbalance_org: Number(form.newbalance_org),
    oldbalance_dest: Number(form.oldbalance_dest),
    newbalance_dest: Number(form.newbalance_dest),
    email: email || null, 
  };


  setLoading(true)
  setResult(null);
  
  

  try {
    const backendResult = await sendTransaction(payload);
    console.log("Backend response:", backendResult);

      if (backendResult.decision === "OTP_REQUIRED") {
      navigate("/otp", {
        state: {
          transaction_id: backendResult.transaction_id,
           email: backendResult.email,
        }  
      });
      
    } else {
      navigate("/result", {
        state: {
          result: backendResult
        }
      });
    }
    // setResult(backendResult);
  } catch (err) {
    console.error(err.message);
  }
};


  return (
    <div className="bg-[#0b1220] p-8 max-w-lg rounded-xl border border-slate-800">
     <h2 className="text-xl font-semibold text-slate-100 mb-6">
        New Transaction
     </h2>

  <form onSubmit={handleSubmit} className="space-y-4">
    <Input
      name="amount"
      placeholder="Amount"
      onChange={handleChange}
    />

    <select
      name="transaction_type"
      onChange={handleChange}
      className="w-full bg-[#111827] border border-slate-700 text-slate-200 
                 rounded-lg px-3 py-2 focus:outline-none focus:ring-2 
                 focus:ring-blue-500"
    >
      <option value="CASH_OUT">CASH_OUT</option>
      <option value="TRANSFER">TRANSFER</option>
      <option value="PAYMENT">PAYMENT</option>
    </select>

    <Input
      name="oldbalance_org"
      placeholder="Sender Old Balance"
      onChange={handleChange}
    />
    <Input
      name="newbalance_org"
      placeholder="Sender New Balance"
      onChange={handleChange}
    />
    <Input
      name="oldbalance_dest"
      placeholder="Receiver Old Balance"
      onChange={handleChange}
    />
    <Input
      name="newbalance_dest"
      placeholder="Receiver New Balance"
      onChange={handleChange}
    />
     <Input
      name="email"
      placeholder="Email (required if OTP is triggered)"
       onChange={(e) => setEmail(e.target.value)}
    />
      <button
      type="submit"
      disabled={loading}
      className={`w-full flex items-center justify-center gap-2 
        ${loading ? "bg-blue-400 cursor-not-allowed" : "bg-blue-600 hover:bg-blue-500"}
        text-white font-medium py-2 rounded-lg transition`}
    >
      {loading ? (
        <>
          <Spinner />
          Processing transaction...
        </>
      ) : (
        "Submit Transaction"
      )}
       </button>
  </form>

   {loading && (
  <div className="fixed inset-0 bg-black/60 flex items-center justify-center z-50">
    <div className="bg-[#0b1220] p-6 rounded-xl border border-slate-700 
                    flex flex-col items-center gap-4">
      <Spinner />
      <p className="text-slate-200 text-sm">
        Analyzing transaction risk…
      </p>
    </div>
  </div>
)}
</div>

    

  );
}




function Input({ name, placeholder, onChange }) {
  return (
    <input
      name={name}
      placeholder={placeholder}
      onChange={onChange}
      className="w-full bg-[#111827] border border-slate-700 
                 text-slate-200 placeholder-slate-400
                 rounded-lg px-3 py-2
                 focus:outline-none focus:ring-2 focus:ring-blue-500"
    />
  );
}

function Spinner() {
  return (
    <div className="w-5 h-5 border-2 border-white border-t-transparent 
                    rounded-full animate-spin" />
  );
}


export default TransactionPage;
