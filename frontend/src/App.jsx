import { useEffect, useState } from "react";
import "./App.css";

const API = import.meta.env.VITE_API_URL || "http://127.0.0.1:8000";

export default function App() {
  const [user, setUser] = useState(null);
  const [dashboard, setDashboard] = useState(null);
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [name, setName] = useState("");
  const [isRegister, setIsRegister] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const [showComplaintForm, setShowComplaintForm] = useState(false);
  const [complaintTitle, setComplaintTitle] = useState("");
  const [complaintDescription, setComplaintDescription] = useState("");
  const [complaintCategory, setComplaintCategory] = useState("Electrical");
  const [complaintLocation, setComplaintLocation] = useState("");
  const [complaintMessage, setComplaintMessage] = useState("");

  async function loadDashboard(token) {
    const response = await fetch(`${API}/api/dashboard`, {
      headers: { Authorization: `Bearer ${token}` },
    });

    const data = await response.json();

    if (!response.ok) {
      throw new Error(data.detail || "Could not load dashboard");
    }

    setDashboard(data);
    setUser(data.user);
  }

  useEffect(() => {
    const token = localStorage.getItem("campuscare_token");
    if (!token) return;

    loadDashboard(token).catch((err) => {
      localStorage.removeItem("campuscare_token");
      setError(err.message);
    });
  }, []);

  async function handleAuth(event) {
    event.preventDefault();
    setLoading(true);
    setError("");

    try {
      if (isRegister) {
        const registerResponse = await fetch(`${API}/api/register`, {
          method: "POST",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({ name, email, password }),
        });

        const registerData = await registerResponse.json();

        if (!registerResponse.ok) {
          throw new Error(registerData.detail || "Registration failed");
        }
      }

      const response = await fetch(`${API}/api/login`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ email, password }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Login failed");
      }

      localStorage.setItem("campuscare_token", data.token);
      await loadDashboard(data.token);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  async function submitComplaint(event) {
    event.preventDefault();
    setComplaintMessage("");

    const token = localStorage.getItem("campuscare_token");

    try {
      const response = await fetch(`${API}/api/complaints`, {
        method: "POST",
        headers: {
          "Content-Type": "application/json",
          Authorization: `Bearer ${token}`,
        },
        body: JSON.stringify({
          title: complaintTitle,
          description: complaintDescription,
          category: complaintCategory,
          location: complaintLocation,
        }),
      });

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not submit complaint");
      }

      setComplaintMessage("Complaint submitted successfully.");
      setComplaintTitle("");
      setComplaintDescription("");
      setComplaintCategory("Electrical");
      setComplaintLocation("");
      setShowComplaintForm(false);

      await loadDashboard(token);
    } catch (err) {
      setComplaintMessage(err.message);
    }
  }

  async function updateComplaintStatus(complaintId, status) {
    const token = localStorage.getItem("campuscare_token");
    setError("");

    try {
      const response = await fetch(
        `${API}/api/complaints/${complaintId}/status`,
        {
          method: "PUT",
          headers: {
            "Content-Type": "application/json",
            Authorization: `Bearer ${token}`,
          },
          body: JSON.stringify({ status }),
        }
      );

      const data = await response.json();

      if (!response.ok) {
        throw new Error(data.detail || "Could not update complaint");
      }

      await loadDashboard(token);
    } catch (err) {
      setError(err.message);
    }
  }

  function logout() {
    localStorage.removeItem("campuscare_token");
    setUser(null);
    setDashboard(null);
    setPassword("");
    setError("");
  }

  if (!user) {
    return (
      <main
        className="main"
        style={{ maxWidth: 480, margin: "8vh auto", padding: 24 }}
      >
        <div className="panel">
          <p className="eyebrow">CAMPUSCARE AI · KL UNIVERSITY</p>
          <h1>{isRegister ? "Create your account" : "Welcome back"}</h1>
          <p className="welcome-copy">
            {isRegister
              ? "Register to access your campus dashboard."
              : "Log in to view your campus dashboard."}
          </p>

          <form onSubmit={handleAuth}>
            {isRegister && (
              <label>
                Name
                <input
                  value={name}
                  onChange={(event) => setName(event.target.value)}
                  required
                />
              </label>
            )}

            <label>
              Email
              <input
                type="email"
                value={email}
                onChange={(event) => setEmail(event.target.value)}
                required
              />
            </label>

            <label>
              Password
              <input
                type="password"
                value={password}
                onChange={(event) => setPassword(event.target.value)}
                minLength={8}
                required
              />
            </label>

            {error && <p role="alert">{error}</p>}

            <button
              className="primary-button full"
              type="submit"
              disabled={loading}
            >
              {loading
                ? "Please wait…"
                : isRegister
                  ? "Create account"
                  : "Log in"}
            </button>
          </form>

          <button
            className="text-button"
            type="button"
            onClick={() => {
              setIsRegister((value) => !value);
              setError("");
            }}
          >
            {isRegister
              ? "Already registered? Log in"
              : "New here? Create an account"}
          </button>
        </div>
      </main>
    );
  }

  const complaints = dashboard?.complaints ?? [];

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark">CC</div>
          <div>
            <strong>CampusCare</strong>
            <span>AI · KL University</span>
          </div>
        </div>

        <p className="nav-label">WORKSPACE</p>
        <nav>
          <button className="nav-item active" type="button">
            ⌂　Overview
          </button>
          <button
            className="nav-item"
            type="button"
            onClick={() =>
              loadDashboard(localStorage.getItem("campuscare_token")).catch(
                (err) => setError(err.message)
              )
            }
          >
            ▤　Refresh complaints
          </button>
        </nav>

        <div className="sidebar-bottom">
          <div className="profile">
            <div className="avatar">
              {user.name?.[0]?.toUpperCase() || "S"}
            </div>
            <div>
              <strong>{user.name}</strong>
              <span>{user.role}</span>
            </div>
            <button className="text-button" type="button" onClick={logout}>
              Log out
            </button>
          </div>
        </div>
      </aside>

      <main className="main">
        <header className="topbar">
          <div className="breadcrumb">
            Workspace <span>/</span> Overview
          </div>
          <div className="top-actions">
            <span className="status-dot" /> API connected
          </div>
        </header>

        <section className="welcome">
          <div>
            <p className="eyebrow">CAMPUSCARE AI</p>
            <h1>{user.role === "admin" ? "Admin dashboard" : "Your campus, in focus."}</h1>
            <p className="welcome-copy">
              Welcome back, {user.name}. These figures come from your database.
            </p>
          </div>
        </section>

        {user.role === "student" && (
          <section className="panel complaint-panel">
            <div className="panel-heading">
              <div>
                <h2>Report an issue</h2>
                <p>Tell the campus team what needs attention.</p>
              </div>
              <button
                className="primary-button"
                type="button"
                onClick={() => {
                  setShowComplaintForm((value) => !value);
                  setComplaintMessage("");
                }}
              >
                {showComplaintForm ? "Close form" : "+ Report an issue"}
              </button>
            </div>

            {complaintMessage && <p role="status">{complaintMessage}</p>}

            {showComplaintForm && (
              <form onSubmit={submitComplaint}>
                <label>
                  Complaint title
                  <input
                    value={complaintTitle}
                    onChange={(event) => setComplaintTitle(event.target.value)}
                    minLength={3}
                    maxLength={120}
                    required
                  />
                </label>

                <label>
                  Description
                  <textarea
                    value={complaintDescription}
                    onChange={(event) =>
                      setComplaintDescription(event.target.value)
                    }
                    minLength={10}
                    maxLength={2000}
                    rows={4}
                    required
                  />
                </label>

                <label>
                  Category
                  <select
                    value={complaintCategory}
                    onChange={(event) =>
                      setComplaintCategory(event.target.value)
                    }
                  >
                    <option>Electrical</option>
                    <option>Water</option>
                    <option>Network</option>
                    <option>Equipment</option>
                    <option>Safety</option>
                    <option>Furniture</option>
                    <option>Cleaning</option>
                    <option>Other</option>
                  </select>
                </label>

                <label>
                  Location
                  <input
                    value={complaintLocation}
                    onChange={(event) =>
                      setComplaintLocation(event.target.value)
                    }
                    placeholder="e.g. Block A, Room 204"
                    minLength={2}
                    maxLength={160}
                    required
                  />
                </label>

                <button className="primary-button" type="submit">
                  Submit complaint
                </button>
              </form>
            )}
          </section>
        )}

        {error && <p role="alert">{error}</p>}

        <section className="stats-grid">
          <article className="stat-card">
            <div className="stat-top">
              <span>{user.role === "admin" ? "All complaints" : "My complaints"}</span>
            </div>
            <strong>{dashboard?.total_complaints ?? 0}</strong>
            <p>Records in the database</p>
          </article>

          <article className="stat-card">
            <div className="stat-top">
              <span>Pending</span>
            </div>
            <strong>{dashboard?.pending_complaints ?? 0}</strong>
            <p>Awaiting action</p>
          </article>

          <article className="stat-card">
            <div className="stat-top">
              <span>Resolved</span>
            </div>
            <strong>{dashboard?.resolved_complaints ?? 0}</strong>
            <p>Marked resolved</p>
          </article>

          <article className="stat-card highlight">
            <div className="stat-top">
              <span>Account role</span>
            </div>
            <strong>{user.role}</strong>
            <p>Access level</p>
          </article>
        </section>

        <section className="content-grid">
          <article className="panel activity-panel">
            <div className="panel-heading">
              <div>
                <h2>{user.role === "admin" ? "All complaints" : "Recent complaints"}</h2>
                <p>
                  {user.role === "admin"
                    ? "Review reports and update their status."
                    : "Latest reports returned by the backend"}
                </p>
              </div>
              <button
                className="text-button"
                type="button"
                onClick={() =>
                  loadDashboard(
                    localStorage.getItem("campuscare_token")
                  ).catch((err) => setError(err.message))
                }
              >
                Refresh ↻
              </button>
            </div>

            {complaints.length === 0 ? (
              <p>No complaint records found for this account.</p>
            ) : (
              <div className="activity-list">
                {complaints.map((item) => (
                  <div className="activity-row" key={item.id}>
                    <div className="activity-symbol water">▤</div>
                    <div className="activity-detail">
                      <strong>{item.title}</strong>
                      <span>
                        {item.student ? `${item.student} · ` : ""}
                        {item.location} · {item.category} · {item.priority}
                      </span>
                    </div>

                    <div className="complaint-actions">
                      <span
                        className={`pill ${
                          item.status?.toLowerCase() === "resolved"
                            ? "resolved"
                            : "pending"
                        }`}
                      >
                        {item.status}
                      </span>

                      {user.role === "admin" && item.status !== "Resolved" && (
                        <button
                          className="primary-button"
                          type="button"
                          onClick={() =>
                            updateComplaintStatus(item.id, "Resolved")
                          }
                        >
                          Mark resolved
                        </button>
                      )}
                    </div>
                  </div>
                ))}
              </div>
            )}
          </article>
        </section>
      </main>
    </div>
  );
}