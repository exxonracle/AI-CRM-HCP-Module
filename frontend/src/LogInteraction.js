import React, { useState } from "react";
import { useDispatch, useSelector } from "react-redux";
import { setResponse } from "./store/responseSlice";

function LogInteraction() {

  const [message, setMessage] = useState("");
  const [hcpName, setHcpName] = useState("");
  const [hospital, setHospital] = useState("");
  const dispatch = useDispatch();
  const response = useSelector((state) => state.response.value);
  const [notes, setNotes] = useState("");

  const logFormInteraction = async () => {

    const res = await fetch("http://127.0.0.1:8000/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({
        message: "log interaction"
      })
    });

    const data = await res.json();
    dispatch(setResponse(JSON.stringify(data.response)));
  };

  const sendMessage = async () => {

    const res = await fetch("http://127.0.0.1:8000/chat", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ message: message })
    });

    const data = await res.json();
    dispatch(setResponse(JSON.stringify(data.response)));
  };

  return (
    <div style={{ padding: "30px", fontFamily: "Inter", display: "flex", gap: "40px" }}>

      <h2>HCP Interaction Log</h2>
      <div style={{ width: "40%" }}>

      <h3>Log Interaction (Form)</h3>

      <input
        type="text"
        placeholder="Doctor Name"
        value={hcpName}
        onChange={(e) => setHcpName(e.target.value)}
      />

      <input
        type="text"
        placeholder="Hospital"
        value={hospital}
        onChange={(e) => setHospital(e.target.value)}
      />

      <input
        type="text"
        placeholder="Interaction Notes"
        value={notes}
        onChange={(e) => setNotes(e.target.value)}
      />

      <button onClick={logFormInteraction}>
        Log Interaction
      </button>

      <hr />
      </div>

      <div style={{ width: "40%" }}>
      <input
        type="text"
        placeholder="Type your interaction command..."
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        style={{ width: "400px", padding: "10px" }}
      />

      <button onClick={sendMessage} style={{ marginLeft: "10px" }}>
        Send
      </button>

      <div style={{ marginTop: "20px" }}>
        <strong>Response:</strong>
        <p>{response}</p>
      </div>
      </div>

    </div>
  );
}

export default LogInteraction;