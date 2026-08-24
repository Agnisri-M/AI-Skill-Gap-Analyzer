import { useState, useEffect } from "react";
import "./App.css";
import Login from "./Login";
import Signup from "./Signup";
import Dashboard from "./Dashboard";

function App() {
  const [user, setUser] = useState(null);
  const [authView, setAuthView] = useState("login");
  const [checkingAuth, setCheckingAuth] = useState(true);

  const [resumeFile, setResumeFile] = useState(null);
  const [jobDescription, setJobDescription] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [view, setView] = useState("analyzer"); // "analyzer" | "history" | "dashboard"
  const [history, setHistory] = useState([]);
  const [historyLoading, setHistoryLoading] = useState(false);

  useEffect(() => {
    const savedUser = localStorage.getItem("user");
    const token = localStorage.getItem("token");
    if (savedUser && token) {
      setUser(JSON.parse(savedUser));
    }
    setCheckingAuth(false);
  }, []);

  const handleLogout = () => {
    localStorage.removeItem("token");
    localStorage.removeItem("user");
    setUser(null);
    setResult(null);
    setHistory([]);
    setView("analyzer");
  };

  const authHeader = () => {
    const token = localStorage.getItem("token");
    return { Authorization: `Bearer ${token}` };
  };

  const handleFileChange = (e) => {
    setResumeFile(e.target.files[0]);
  };

  const handleSubmit = async (e) => {
    e.preventDefault();
    setError("");
    setResult(null);

    if (!resumeFile) {
      setError("Please upload a resume PDF.");
      return;
    }
    if (!jobDescription.trim()) {
      setError("Please enter a job description.");
      return;
    }

    const formData = new FormData();
    formData.append("resume", resumeFile);
    formData.append("job_description", jobDescription);

    try {
      setLoading(true);
      const response = await fetch("http://127.0.0.1:5000/upload-resume", {
        method: "POST",
        headers: authHeader(),
        body: formData,
      });

      const data = await response.json();

      if (response.status === 401) {
        setError("Session expired. Please log in again.");
        handleLogout();
        return;
      }

      if (!response.ok) {
        setError(data.error || "Something went wrong.");
      } else {
        setResult(data);
      }
    } catch (err) {
      setError("Could not connect to server. Is the backend running?");
    } finally {
      setLoading(false);
    }
  };

  const handleClear = () => {
    setResumeFile(null);
    setJobDescription("");
    setResult(null);
    setError("");
    const fileInput = document.getElementById("resumeInput");
    if (fileInput) fileInput.value = "";
  };

  const fetchHistory = async () => {
    try {
      setHistoryLoading(true);
      const response = await fetch("http://127.0.0.1:5000/history", {
        headers: authHeader(),
      });

      if (response.status === 401) {
        setError("Session expired. Please log in again.");
        handleLogout();
        return;
      }

      const data = await response.json();
      setHistory(data);
    } catch (err) {
      setError("Could not load history.");
    } finally {
      setHistoryLoading(false);
    }
  };

  const goToHistory = () => {
    fetchHistory();
    setView("history");
  };

  const goToDashboard = () => {
    setView("dashboard");
  };

  const goToAnalyzer = () => {
    setView("analyzer");
  };

  const getScoreColor = (score) => {
    if (score >= 75) return "#2ecc71";
    if (score >= 50) return "#f39c12";
    return "#e74c3c";
  };

  if (checkingAuth) {
    return null;
  }

  if (!user) {
    return authView === "login" ? (
      <Login
        onLoginSuccess={(u) => setUser(u)}
        switchToSignup={() => setAuthView("signup")}
      />
    ) : (
      <Signup
        onSignupSuccess={(u) => setUser(u)}
        switchToLogin={() => setAuthView("login")}
      />
    );
  }

  return (
    <div className="page">
      <div className="container">
        <div className="header">
          <h1>AI Skill Gap Analyzer</h1>
          <div className="header-actions">
            <span className="user-greeting">Hi, {user.name}</span>
            {view !== "analyzer" && (
              <button className="link-btn" onClick={goToAnalyzer}>
                ← Analyzer
              </button>
            )}
            {view !== "dashboard" && (
              <button className="link-btn" onClick={goToDashboard}>
                Dashboard
              </button>
            )}
            {view !== "history" && (
              <button className="link-btn" onClick={goToHistory}>
                History
              </button>
            )}
            <button className="link-btn logout-btn" onClick={handleLogout}>
              Logout
            </button>
          </div>
        </div>

        {view === "analyzer" && (
          <>
            <form onSubmit={handleSubmit} className="form">
              <label>
                Upload Resume (PDF)
                <input
                  id="resumeInput"
                  type="file"
                  accept=".pdf"
                  onChange={handleFileChange}
                />
              </label>

              <label>
                Job Description
                <textarea
                  rows="6"
                  placeholder="Paste job description here..."
                  value={jobDescription}
                  onChange={(e) => setJobDescription(e.target.value)}
                />
              </label>

              <div className="button-row">
                <button type="submit" disabled={loading}>
                  {loading ? (
                    <span className="spinner-wrap">
                      <span className="spinner"></span> Analyzing...
                    </span>
                  ) : (
                    "Analyze"
                  )}
                </button>
                <button
                  type="button"
                  className="secondary-btn"
                  onClick={handleClear}
                  disabled={loading}
                >
                  Clear
                </button>
              </div>
            </form>

            {error && <p className="error">{error}</p>}

            {result && (
              <div className="results">
                <div className="score-section">
                  <div
                    className="score-circle"
                    style={{
                      background: `conic-gradient(${getScoreColor(
                        result.match_score
                      )} ${result.match_score * 3.6}deg, #e9ecef 0deg)`,
                    }}
                  >
                    <div className="score-inner">
                      <span>{result.match_score}%</span>
                    </div>
                  </div>
                  <p className="score-label">Match Score</p>
                </div>

                <div className="skills-grid">
                  <div className="skill-box matched">
                    <h3>✅ Matched Skills</h3>
                    <ul>
                      {result.matched_skills?.map((skill, i) => (
                        <li key={i}>{skill}</li>
                      ))}
                    </ul>
                  </div>

                  <div className="skill-box missing">
                    <h3>⚠️ Missing Skills</h3>
                    <ul>
                      {result.missing_skills?.map((skill, i) => (
                        <li key={i}>{skill}</li>
                      ))}
                    </ul>
                  </div>
                </div>

                <h3 className="roadmap-title">📚 Learning Roadmap</h3>
                <div className="roadmap">
                  {result.roadmap?.map((item, i) => (
                    <div className="roadmap-card" key={i}>
                      <div className="week-badge">Week {item.week}</div>
                      <div>
                        <strong>{item.skill}</strong>
                        <p>{item.task}</p>
                      </div>
                    </div>
                  ))}
                </div>

                <h3 className="roadmap-title">🎤 Interview Prep</h3>
                <div className="interview-list">
                  {result.interview_questions?.map((item, i) => (
                    <div className="interview-card" key={i}>
                      <div className="interview-top">
                        <span className={`type-badge ${item.type}`}>
                          {item.type}
                        </span>
                      </div>
                      <p className="interview-question">{item.question}</p>
                      <p className="interview-tip">💡 {item.tip}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}
          </>
        )}

        {view === "history" && (
          <div className="history-section">
            <h2>Past Analyses</h2>
            {historyLoading && <p>Loading history...</p>}
            {!historyLoading && history.length === 0 && (
              <p>No past analyses yet.</p>
            )}
            {!historyLoading &&
              history.map((item) => (
                <div className="history-card" key={item.id}>
                  <div className="history-top">
                    <span
                      className="history-score"
                      style={{ color: getScoreColor(item.match_score) }}
                    >
                      {item.match_score}% Match
                    </span>
                    <span className="history-date">
                      {new Date(item.created_at).toLocaleString()}
                    </span>
                  </div>
                  <p className="history-jd">
                    {item.job_description.slice(0, 120)}
                    {item.job_description.length > 120 ? "..." : ""}
                  </p>
                  <div className="history-tags">
                    {item.missing_skills.slice(0, 5).map((skill, i) => (
                      <span className="tag" key={i}>
                        {skill}
                      </span>
                    ))}
                  </div>
                </div>
              ))}
          </div>
        )}

        {view === "dashboard" && <Dashboard authHeader={authHeader} />}
      </div>
    </div>
  );
}

export default App; 