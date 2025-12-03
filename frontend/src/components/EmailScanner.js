import React, { useEffect, useState } from "react";
import { API } from "../api";

export default function EmailScanner() {
  const [emails, setEmails] = useState([]);

  const loadEmails = async () => {
    const res = await API.get("/scan_gmail?limit=5");
    setEmails(res.data);
  };

  useEffect(() => {
    loadEmails();
    const interval = setInterval(loadEmails, 30000);
    return () => clearInterval(interval);
  }, []);

  return (
    <div>
      <h2>Inbox Scan (Last 5 Emails)</h2>
      <button onClick={loadEmails}>Refresh</button>

      {emails.map((e, i) => (
        <div
          key={i}
          style={{
            marginTop: 15,
            padding: 10,
            border: "1px solid #888",
            backgroundColor: e.prediction === "spam" ? "#ffcccc" : "#ccffcc",
          }}
        >
          <h4>
            {e.subject} → {e.prediction.toUpperCase()} ({e.confidence}%)
          </h4>
          <p>{e.body}</p>
        </div>
      ))}
    </div>
  );
}
