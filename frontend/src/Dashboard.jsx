import { useState, useEffect } from "react";
import {
  LineChart,
  Line,
  BarChart,
  Bar,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

function Dashboard({ authHeader }) {
  const [stats, setStats] = useState(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");

  useEffect(() => {
    fetchStats();
  }, []);

  const fetchStats = async () => {
    try {
      setLoading(true);
      const response = await fetch("http://127.0.0.1:5000/stats", {
        headers: authHeader(),
      });
      const data = await response.json();
      setStats(data);
    } catch (err) {
      setError("Could not load dashboard stats.");
    } finally {
      setLoading(false);
    }
  };

  if (loading) return <p>Loading dashboard...</p>;
  if (error) return <p className="error">{error}</p>;
  if (!stats) return null;

  if (stats.total_analyses === 0) {
    return (
      <div className="dashboard-empty">
        <p>No analyses yet. Run your first analysis to see stats here!</p>
      </div>
    );
  }

  return (
    <div className="dashboard">
      <div className="stats-cards">
        <div className="stat-card">
          <span className="stat-number">{stats.total_analyses}</span>
          <span className="stat-label">Total Analyses</span>
        </div>
        <div className="stat-card">
          <span className="stat-number">{stats.average_score}%</span>
          <span className="stat-label">Average Match Score</span>
        </div>
        <div className="stat-card">
          <span className="stat-number">
            {stats.top_missing_skills[0]?.skill || "—"}
          </span>
          <span className="stat-label">Top Missing Skill</span>
        </div>
      </div>

      <div className="chart-section">
        <h3>Match Score Trend</h3>
        <ResponsiveContainer width="100%" height={220}>
          <LineChart data={stats.score_trend}>
            <CartesianGrid strokeDasharray="3 3" stroke="#eee" />
            <XAxis dataKey="date" tick={{ fontSize: 12 }} />
            <YAxis domain={[0, 100]} tick={{ fontSize: 12 }} />
            <Tooltip />
            <Line
              type="monotone"
              dataKey="score"
              stroke="#4361ee"
              strokeWidth={2}
              dot={{ r: 4 }}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>

      <div className="chart-section">
        <h3>Most Frequently Missing Skills</h3>
        <ResponsiveContainer width="100%" height={220}>
          <BarChart data={stats.top_missing_skills}>
            <CartesianGrid strokeDasharray="3 3" stroke="#eee" />
            <XAxis dataKey="skill" tick={{ fontSize: 12 }} />
            <YAxis allowDecimals={false} tick={{ fontSize: 12 }} />
            <Tooltip />
            <Bar dataKey="count" fill="#e74c3c" radius={[4, 4, 0, 0]} />
          </BarChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}

export default Dashboard;