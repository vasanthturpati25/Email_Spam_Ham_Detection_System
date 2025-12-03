import React, { useState } from "react";
import { API } from "../api";

export default function PredictForm() {
  const [text, setText] = useState("");
  const [result, setResult] = useState(null);

  const predict = async () => {
    const res = await API.post("/predict", { text });
    setResult(res.data);
  };

  return (
    <div>
      <h2>Check Email for Spam</h2>

      <textarea
        rows={8}
        cols={70}
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <br />
      <button onClick={predict}>Predict</button>

      {result && (
        <div
          style={{
            marginTop: 12,
            padding: 10,
            backgroundColor: result.prediction === "spam" ? "#ffb3b3" : "#b3ffb3",
          }}
        >
          <strong>{result.prediction.toUpperCase()}</strong> (
          {result.confidence}%)
        </div>
      )}
    </div>
  );
}
