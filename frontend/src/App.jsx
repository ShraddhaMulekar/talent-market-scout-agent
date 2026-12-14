import { useState } from "react";
import axios from "axios";
import "./App.css";

const API = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

function App() {
  const [jobRole, setJobRole] = useState("");
  const [location, setLocation] = useState("");
  const [experience, setExperience] = useState("");

  const [threadId, setThreadId] = useState("");
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");

  const [report, setReport] = useState(null);
  const [marketData, setMarketData] = useState(null);

  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const processResponse = (data) => {
    const result = data.result;

    if (data.thread_id) {
      setThreadId(data.thread_id);
    }

    if (result.__interrupt__) {
      setQuestion(result.__interrupt__[0].value);
      return;
    }

    setQuestion("");
    setReport(result.market_report || null);
    setMarketData(result.market_data || null);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();

    setLoading(true);
    setError("");
    setReport(null);
    setMarketData(null);
    setQuestion("");

    try {
      const response = await axios.post(`${API}/hiring-request`, {
        job_role: jobRole,
        location,
        experience,
      });

      processResponse(response.data);
    } catch (err) {
      setError("Unable to connect to the backend.");
    } finally {
      setLoading(false);
    }
  };

  const handleClarification = async (e) => {
    e.preventDefault();

    if (!answer.trim()) return;

    setLoading(true);
    setError("");

    try {
      const response = await axios.post(`${API}/clarify`, {
        answer,
        thread_id: threadId,
      });

      setAnswer("");
      processResponse(response.data);
    } catch (err) {
      setError("Unable to submit clarification.");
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
        />

        <label>Location</label>
        <input
          value={location}
          onChange={(e) => setLocation(e.target.value)}
          placeholder="Pune"
        />

        <label>Experience (optional)</label>
        <input
          value={experience}
          onChange={(e) => setExperience(e.target.value)}
          placeholder="1 year"
        />

        <button type="submit" disabled={loading}>
          {loading ? "Processing..." : "Generate Market Report"}
        </button>
      </form>

      {question && (
        <div className="clarification">
          <h2>Additional Information Required</h2>
          <p>{question}</p>

          <form onSubmit={handleClarification}>
            <input
              value={answer}
              onChange={(e) => setAnswer(e.target.value)}
              placeholder="Enter your answer"
              required
            />

            <button type="submit" disabled={loading}>
              {loading ? "Submitting..." : "Submit Answer"}
            </button>
          </form>
        </div>
      )}

      {error && <p className="error">{error}</p>}

      {report && (
        <div className="report">
          <h2>Market Research Report</h2>

          <h3>Summary</h3>
          <p>{report.summary}</p>

          <h3>Market Outlook</h3>
          <p>{report.outlook}</p>
          <p>{report.outlook_reason}</p>

          <h3>Market Insights</h3>
          {report.insights?.map((item, index) => (
            <div key={index}>
              <p>{item.insight}</p>
              <small>
                Confidence: {item.confidence} | Jobs: {item.job_count}
              </small>
            </div>
          ))}

          <h3>Recommendations</h3>
          <ul>
            {report.recommendations?.map((item, index) => (
              <li key={index}>{item}</li>
            ))}
          </ul>

          <h3>Market Statistics</h3>
          <p>Total Jobs: {marketData?.total_jobs ?? "N/A"}</p>
          <p>
            Average Salary: ₹
            {marketData?.salary_statistics?.average?.toLocaleString("en-IN", {
              maximumFractionDigits: 0,
            }) ?? "N/A"}
          </p>

          <p>
            Median Salary: ₹
            {marketData?.salary_statistics?.median?.toLocaleString("en-IN", {
              maximumFractionDigits: 0,
            }) ?? "N/A"}
          </p>

          <h3>Run Notes</h3>
          <ul>
            {report.run_notes?.map((item, index) => (
              <li key={index}>{item}</li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default App;
