import { Routes, Route } from "react-router-dom";
import AppLayout from "./layout/AppLayout";

import Dashboard from "./pages/Dashboard";
import TransactionPage from "./pages/TransactionPage";
import ResultPage from "./pages/ResultPage";
import OtpPage from "./pages/OtpPage";

function App() {
  return (
    <Routes>
      {/* Layout wrapper */}
      <Route element={<AppLayout />}>
        <Route path="/" element={<Dashboard />} />
        <Route path="/transaction" element={<TransactionPage />} />
        <Route path="/result" element={<ResultPage />} />
        <Route path="/otp" element={<OtpPage />} />
      </Route>
    </Routes>
  );
}

export default App;