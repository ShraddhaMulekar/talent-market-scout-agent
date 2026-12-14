
import { useState } from "react";
import axios from "axios";
import "./App.css";

function App() {
  const [jobRole, setJobRole] = useState("");
  const [location, setLocation] = useState("");
  const [experience, setExperience] = useState("");
  const [loading, setLoading] = useState(false);
  const [result, setResult] = useState(null);
  const [error, setError] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();

    setLoading(true);
    setError("");
    setResult(null);

    try {
      const response = await axios.post(
        "http://127.0.0.1:8000/hiring-request",
        {
          job_role: jobRole,
          location,
          experience,
        }
      );

      setResult(response.data);
    } catch (err) {
      setError("Unable to connect to the backend. Check whether FastAPI is running.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <h1>Talent Market Scout</h1>
      <p>AI-powered talent market research agent</p>

      <form onSubmit={handleSubmit}>
        <label>Job Role</label>
        <input
          value={jobRole}
          onChange={(e) => setJobRole(e.target.value)}
          placeholder="Python Developer"
          required
        />

        <label>Location</label>
        <input
          value={location}
          onChange={(e) => setLocation(e.target.value)}
          placeholder="Pune"
          required
        />

        <label>Experience (optional)</label>
        <input
          value={experience}
          onChange={(e) => setExperience(e.target.value)}
          placeholder="1 year"
        />

        <button type="submit" disabled={loading}>
          {loading ? "Generating..." : "Generate Market Report"}
        </button>
      </form>

      {error && <p className="error">{error}</p>}

      {result && (
        <pre>{JSON.stringify(result, null, 2)}</pre>
      )}
    </div>
  );
}

export default App;