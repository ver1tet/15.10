import { useEffect, useState } from "react";

const API_BASE = "http://127.0.0.1:8000/api";

const TABS = [
  { id: "vacancies", label: "Вакансії" },
  { id: "employees", label: "Співробітники" },
  { id: "departments", label: "Відділи" },
  { id: "news", label: "Новини" },
  { id: "offices", label: "Офіси" },
];

export default function App() {
  const [data, setData] = useState(null);
  const [activeTab, setActiveTab] = useState("vacancies");
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [logs, setLogs] = useState([]);

  const [form, setForm] = useState({
    title: "",
    location: "Одеса / Remote",
    tech_stack: "React, TypeScript, Django API",
    salary_usd: "2400",
  });

  const pushLog = (method, url, status, note) => {
    const time = new Date().toLocaleTimeString("uk-UA");
    setLogs((prev) => [{ time, method, url, status, note }, ...prev].slice(0, 8));
  };

  const loadOverview = async () => {
    setLoading(true);
    setError("");
    const url = `${API_BASE}/overview/`;
    try {
      const response = await fetch(url);
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }
      const json = await response.json();
      setData(json);
      pushLog("GET", url, response.status, `Отримано дані компанії ${json.company}`);
    } catch (err) {
      setError(`Не вдалося підключитися до Django-сервера (${url}): ${err.message}`);
      pushLog("GET", url, "ERR", err.message);
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadOverview();
  }, []);

  const handleCreateVacancy = async (event) => {
    event.preventDefault();
    const url = `${API_BASE}/vacancies/`;
    try {
      const response = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          title: form.title,
          location: form.location,
          tech_stack: form.tech_stack,
          salary_usd: form.salary_usd ? Number(form.salary_usd) : null,
          is_open: true,
        }),
      });
      const json = await response.json();
      if (!response.ok) {
        throw new Error(json.error || `HTTP ${response.status}`);
      }
      pushLog("POST", url, response.status, `Створено вакансію #${json.id} «${json.title}»`);
      setForm({ ...form, title: "" });
      await loadOverview();
    } catch (err) {
      setError(`Помилка POST-запиту: ${err.message}`);
      pushLog("POST", url, "ERR", err.message);
    }
  };

  const handleDeleteVacancy = async (id, title) => {
    const url = `${API_BASE}/vacancies/${id}/`;
    try {
      const response = await fetch(url, { method: "DELETE" });
      if (!response.ok) {
        throw new Error(`HTTP ${response.status}`);
      }
      pushLog("DELETE", url, response.status, `Видалено вакансію #${id} «${title}»`);
      await loadOverview();
    } catch (err) {
      setError(`Помилка DELETE-запиту: ${err.message}`);
      pushLog("DELETE", url, "ERR", err.message);
    }
  };

  return (
    <div className="page">
      <header className="hero">
        <div>
          <span className="pill">REACT 19 + VITE ⇄ DJANGO JSON API</span>
          <h1>{data ? `${data.company} — React Client` : "NovaSphere — React Client"}</h1>
          <p className="subtitle">
            Окремий локальний клієнт (<code>127.0.0.1:5173</code>), що надсилає CORS-запити на Django-сервер (<code>127.0.0.1:8000</code>)
          </p>
        </div>
        <div className="hero-actions">
          <span className={`status-badge ${data && !error ? "ok" : "err"}`}>
            {data && !error ? "● Django API Online" : "● Очікування API"}
          </span>
          <button className="btn" onClick={loadOverview} disabled={loading}>
            {loading ? "Завантаження..." : "↻ Оновити GET /api/overview/"}
          </button>
        </div>
      </header>

      {error && <div className="error-box">{error}</div>}

      {data && (
        <>
          <section className="stats-grid">
            <div className="stat-card"><strong>{data.counts.departments}</strong><span>Відділи</span></div>
            <div className="stat-card"><strong>{data.counts.employees}</strong><span>Співробітники</span></div>
            <div className="stat-card"><strong>{data.counts.news}</strong><span>Новини</span></div>
            <div className="stat-card"><strong>{data.counts.offices}</strong><span>Офіси</span></div>
            <div className="stat-card"><strong>{data.counts.vacancies}</strong><span>Вакансії</span></div>
          </section>

          <nav className="tabs">
            {TABS.map((tab) => (
              <button
                key={tab.id}
                className={`tab ${activeTab === tab.id ? "active" : ""}`}
                onClick={() => setActiveTab(tab.id)}
              >
                {tab.label} ({data.counts[tab.id]})
              </button>
            ))}
          </nav>

          {activeTab === "vacancies" && (
            <div className="split">
              <form className="panel" onSubmit={handleCreateVacancy}>
                <h2>POST /api/vacancies/ — Нова вакансія</h2>
                <label>
                  Назва вакансії
                  <input
                    type="text"
                    placeholder="Frontend React Developer"
                    value={form.title}
                    onChange={(e) => setForm({ ...form, title: e.target.value })}
                    required
                  />
                </label>
                <label>
                  Локація
                  <input
                    type="text"
                    value={form.location}
                    onChange={(e) => setForm({ ...form, location: e.target.value })}
                    required
                  />
                </label>
                <label>
                  Технологічний стек
                  <input
                    type="text"
                    value={form.tech_stack}
                    onChange={(e) => setForm({ ...form, tech_stack: e.target.value })}
                    required
                  />
                </label>
                <label>
                  Зарплата (USD)
                  <input
                    type="number"
                    value={form.salary_usd}
                    onChange={(e) => setForm({ ...form, salary_usd: e.target.value })}
                  />
                </label>
                <button type="submit" className="btn primary">
                  + Відправити POST на Django
                </button>
              </form>

              <div className="panel">
                <h2>Вакансії з Django SQLite ({data.vacancies.length})</h2>
                <div className="card-list">
                  {data.vacancies.map((v) => (
                    <div className="item-card" key={v.id}>
                      <div>
                        <div className="item-title">
                          #{v.id} {v.title}
                          <span className={`tag ${v.is_open ? "open" : "closed"}`}>
                            {v.is_open ? "Відкрита" : "Закрита"}
                          </span>
                        </div>
                        <div className="item-meta">{v.location} · {v.salary_usd ? `$${v.salary_usd}` : "За співбесідою"}</div>
                        <div className="item-desc">{v.tech_stack}</div>
                      </div>
                      <button
                        className="btn danger"
                        onClick={() => handleDeleteVacancy(v.id, v.title)}
                      >
                        DELETE
                      </button>
                    </div>
                  ))}
                </div>
              </div>
            </div>
          )}

          {activeTab === "employees" && (
            <div className="panel">
              <h2>Співробітники з Django SQLite ({data.employees.length})</h2>
              <div className="cards-2">
                {data.employees.map((e) => (
                  <div className="item-card" key={e.id}>
                    <div>
                      <div className="item-title">{e.full_name}</div>
                      <div className="item-meta">{e.role} · {e.department || "Без відділу"} · {e.experience_years} р. досвіду</div>
                      <div className="item-desc">{e.bio}</div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {activeTab === "departments" && (
            <div className="panel">
              <h2>Відділи з Django SQLite ({data.departments.length})</h2>
              <div className="cards-2">
                {data.departments.map((d) => (
                  <div className="item-card" key={d.id}>
                    <div>
                      <div className="item-title">{d.name}</div>
                      <div className="item-meta">Керівник: {d.head_name} · Команда: {d.team_size} осіб</div>
                      <div className="item-desc">{d.focus}</div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {activeTab === "news" && (
            <div className="panel">
              <h2>Новини з Django SQLite ({data.news.length})</h2>
              <div className="card-list">
                {data.news.map((n) => (
                  <div className="item-card" key={n.id}>
                    <div>
                      <div className="item-title">{n.title} <span className="tag open">{n.category}</span></div>
                      <div className="item-meta">{n.published_at}</div>
                      <div className="item-desc">{n.summary}</div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}

          {activeTab === "offices" && (
            <div className="panel">
              <h2>Офіси з Django SQLite ({data.offices.length})</h2>
              <div className="cards-2">
                {data.offices.map((o) => (
                  <div className="item-card" key={o.id}>
                    <div>
                      <div className="item-title">{o.city}</div>
                      <div className="item-meta">{o.address}</div>
                      <div className="item-desc">{o.phone} · {o.email} · {o.working_hours}</div>
                    </div>
                  </div>
                ))}
              </div>
            </div>
          )}
        </>
      )}

      <section className="panel log-panel">
        <h2>Журнал HTTP-запитів (React → Django)</h2>
        {logs.length === 0 ? (
          <p className="item-meta">Запитів ще не було.</p>
        ) : (
          <ul className="log-list">
            {logs.map((entry, idx) => (
              <li key={idx}>
                <span className="log-time">[{entry.time}]</span>
                <span className={`log-method ${entry.method.toLowerCase()}`}>{entry.method}</span>
                <code>{entry.url}</code>
                <span className="log-status">HTTP {entry.status}</span>
                <span className="log-note">{entry.note}</span>
              </li>
            ))}
          </ul>
        )}
      </section>
    </div>
  );
}
