import React from "react";
import PredictForm from "./components/PredictForm";
import EmailScanner from "./components/EmailScanner";

function App() {
  return (
    <div style={{ padding: 20 }}>
      <h1>Email Spam Detector</h1>
      <PredictForm />
      <hr />
      <EmailScanner />
    </div>
  );
}

export default App;
