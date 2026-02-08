import { useState } from "react";
import { sendTransaction } from "../api/predictApi";


function TransactionPage() {
  const [form, setForm] = useState({
    amount: "",
    transaction_type: "CASH_OUT",
    oldbalance_org: "",
    newbalance_org: "",
    oldbalance_dest: "",
    newbalance_dest: "",
  });

  const handleChange = (e) => {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  };

  const handleSubmit =async (e) => {
    e.preventDefault();

    console.log("RAW transaction data:", form);
     try {
    const result = await sendTransaction(form);
    console.log("Backend response:", result);
  } catch (err) {
    console.error(err.message);
  }

    // Next step: send this to backend
  };

  return (
    <div style={{ padding: "30px", maxWidth: "500px" }}>
      <h2>New Transaction</h2>

      <form onSubmit={handleSubmit}>
        <input name="amount" placeholder="Amount" onChange={handleChange} />
        <br /><br />

        <select name="transaction_type" onChange={handleChange}>
          <option value="CASH_OUT">CASH_OUT</option>
          <option value="TRANSFER">TRANSFER</option>
          <option value="PAYMENT">PAYMENT</option>
        </select>
        <br /><br />

        <input name="oldbalance_org" placeholder="Sender Old Balance" onChange={handleChange} />
        <br /><br />

        <input name="newbalance_org" placeholder="Sender New Balance" onChange={handleChange} />
        <br /><br />

        <input name="oldbalance_dest" placeholder="Receiver Old Balance" onChange={handleChange} />
        <br /><br />

        <input name="newbalance_dest" placeholder="Receiver New Balance" onChange={handleChange} />
        <br /><br />

        <button type="submit">Submit Transaction</button>
      </form>
    </div>
  );
}

export default TransactionPage;
