import { useState } from "react";
import axios from "axios";

function App() {

  const [message, setMessage] = useState("");

  const [response, setResponse] = useState("");

  const sendMessage = async () => {

    const res = await axios.post(
      "http://127.0.0.1:8000/chat",
      {
        message: message
      }
    );

    setResponse(res.data.response);
  };

  return (

    <div style={{ padding: 40 }}>

      <h1>Agentic AI</h1>

      <input
        type="text"
        value={message}
        onChange={(e) =>
          setMessage(e.target.value)
        }
      />

      <button onClick={sendMessage}>
        Send
      </button>

      <h3>AI Response:</h3>

      <p>{response}</p>

    </div>
  );
}

export default App;