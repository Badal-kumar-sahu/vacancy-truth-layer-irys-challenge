
"use client";

import { useCallback, useEffect, useMemo, useState } from "react";

const API_URL = (
  process.env.NEXT_PUBLIC_API_URL ||
  (process.env.NODE_ENV === "development" ? "http://127.0.0.1:8000" : "")
).replace(/\/$/, "");

type Dashboard = {
  total_vacancies: number;
  active: number;
  mismatches: number;
  stale: number;
  unverified: number;
  consistent: number;
  review: number;
};

type Vacancy = {
  id: number;
  vacancy_code: string;
  job_title: string;
  company_name: string;
  official_status: string;
  source_name: string;
  classification: string;
  listing_count: number;
};

type Listing = {
  id: number;
  vacancy_id: number;
  platform: string;
  public_status: string;
  listing_url: string | null;
  notes: string | null;
  job_title: string;
  company_name: string;
  vacancy_code: string;
  classification: string;
};

type AuditEntry = {
  id: number;
  action: string;
  entity_type: string;
  entity_id: number | null;
  details: string | null;
  created_at: string;
};

type Tab = "overview" | "vacancies" | "investigations" | "audit";

function Status({ value }: { value: string }) {
  const styles: Record<string, string> = {
    CONSISTENT: "status-green",
    MISMATCH: "status-red",
    STALE: "status-amber",
    UNVERIFIED: "status-gray",
    REVIEW: "status-blue",
    ACTIVE: "status-green",
    FILLED: "status-gray",
    PAUSED: "status-amber",
    CANCELLED: "status-red",
    EXPIRED: "status-gray",
    REMOVED: "status-gray",
  };

  return (
    <span className={`status ${styles[value] || "status-gray"}`}>
      <span className="status-dot" />
      {value.replaceAll("_", " ")}
    </span>
  );
}

function Metric({
  label,
  value,
  detail,
  tone,
}: {
  label: string;
  value: number;
  detail: string;
  tone: string;
}) {
  return (
    <div className="metric-card">
      <div className="metric-top">
        <span className="metric-label">{label}</span>
        <span className={`metric-indicator ${tone}`} />
      </div>
      <div className="metric-value">{value.toString().padStart(2, "0")}</div>
      <div className="metric-detail">{detail}</div>
    </div>
  );
}

export default function Home() {
  const [tab, setTab] = useState<Tab>("overview");
  const [dashboard, setDashboard] = useState<Dashboard | null>(null);
  const [vacancies, setVacancies] = useState<Vacancy[]>([]);
  const [listings, setListings] = useState<Listing[]>([]);
  const [audit, setAudit] = useState<AuditEntry[]>([]);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [search, setSearch] = useState("");
  const [filter, setFilter] = useState("ALL");
  const [selected, setSelected] = useState<number | null>(null);
  const [newStatus, setNewStatus] = useState("ACTIVE");
  const [evidence, setEvidence] = useState("");
  const [saving, setSaving] = useState(false);
  const [notice, setNotice] = useState("");

  const loadData = useCallback(async () => {
    try {
      setError("");
      const [dashboardRes, vacanciesRes, listingsRes, auditRes] =
        await Promise.all([
          fetch(`${API_URL}/api/dashboard`, { cache: "no-store" }),
          fetch(`${API_URL}/api/vacancies`, { cache: "no-store" }),
          fetch(`${API_URL}/api/listings`, { cache: "no-store" }),
          fetch(`${API_URL}/api/audit`, { cache: "no-store" }),
        ]);

      if (![dashboardRes, vacanciesRes, listingsRes, auditRes].every((r) => r.ok)) {
        throw new Error("The API returned an unsuccessful response.");
      }

      const [dashboardData, vacancyData, listingData, auditData] =
        await Promise.all([
          dashboardRes.json(),
          vacanciesRes.json(),
          listingsRes.json(),
          auditRes.json(),
        ]);

      setDashboard(dashboardData);
      setVacancies(vacancyData);
      setListings(listingData);
      setAudit(auditData);
    } catch {
      setError(
        `Unable to connect to the API at ${API_URL}. Check that the FastAPI backend is running.`
      );
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => {
    void loadData();
    const timer = window.setInterval(() => void loadData(), 30000);
    return () => window.clearInterval(timer);
  }, [loadData]);

  const filteredVacancies = useMemo(() => {
    return vacancies.filter((vacancy) => {
      const text = `${vacancy.vacancy_code} ${vacancy.job_title} ${vacancy.company_name}`.toLowerCase();
      const matchesSearch = text.includes(search.toLowerCase());
      const matchesFilter =
        filter === "ALL" || vacancy.classification === filter;
      return matchesSearch && matchesFilter;
    });
  }, [vacancies, search, filter]);

  const selectedVacancy = vacancies.find((v) => v.id === selected);
  const selectedListings = listings.filter((l) => l.vacancy_id === selected);

  async function updateStatus() {
    if (!selectedVacancy) return;

    setSaving(true);
    setNotice("");

    try {
      const response = await fetch(
        `${API_URL}/api/vacancies/${selectedVacancy.id}/status`,
        {
          method: "PATCH",
          headers: { "Content-Type": "application/json" },
          body: JSON.stringify({
            official_status: newStatus,
            evidence_note: evidence || "Status manually updated in the dashboard.",
            changed_by: "Dashboard user",
          }),
        }
      );

      if (!response.ok) {
        throw new Error("Status update failed.");
      }

      setNotice("Vacancy status updated successfully.");
      setEvidence("");
      await loadData();
    } catch {
      setNotice("Unable to update the vacancy. Please check the API.");
    } finally {
      setSaving(false);
    }
  }

  const navItems: { id: Tab; label: string; number: string }[] = [
    { id: "overview", label: "Overview", number: "01" },
    { id: "vacancies", label: "Vacancy registry", number: "02" },
    { id: "investigations", label: "Investigations", number: "03" },
    { id: "audit", label: "Audit trail", number: "04" },
  ];

  return (
    <main className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-mark">VT</div>
          <div>
            <div className="brand-name">VACANCY<span>TRUTH</span></div>
            <div className="brand-caption">RECONCILIATION SYSTEM</div>
          </div>
        </div>

        <div className="sidebar-section">WORKSPACE</div>
        <nav className="nav-list">
          {navItems.map((item) => (
            <button
              key={item.id}
              onClick={() => setTab(item.id)}
              className={`nav-item ${tab === item.id ? "nav-active" : ""}`}
            >
              <span className="nav-number">{item.number}</span>
              <span>{item.label}</span>
              {tab === item.id && <span className="nav-arrow">â†—</span>}
            </button>
          ))}
        </nav>

        <div className="sidebar-bottom">
          <div className="system-box">
            <div className="system-heading">
              <span className="live-dot" />
              SYSTEM STATUS
            </div>
            <div className="system-value">API CONNECTIVITY</div>
            <div className="system-sub">Automatic refresh Â· 30 seconds</div>
          </div>
          <div className="sidebar-footer">
            <span>PROTOTYPE EDITION</span>
            <span>V 1.0.0</span>
          </div>
        </div>
      </aside>

      <section className="main-area">
        <header className="topbar">
          <div className="breadcrumb">
            WORKSPACE <span>/</span>{" "}
            {tab === "overview"
              ? "COMMAND CENTER"
              : tab === "vacancies"
                ? "VACANCY REGISTRY"
                : tab === "investigations"
                  ? "INVESTIGATIONS"
                  : "AUDIT TRAIL"}
          </div>
          <div className="topbar-right">
            <span className="environment-label">RESEARCH ENVIRONMENT</span>
            <button className="refresh-button" onClick={() => void loadData()}>
              â†» <span>Refresh data</span>
            </button>
          </div>
        </header>

        <div className="content">
          <div className="page-heading">
            <div>
              <div className="eyebrow">VACANCY INTELLIGENCE / 001</div>
              <h1>
                {tab === "overview"
                  ? "Command Center"
                  : tab === "vacancies"
                    ? "Vacancy Registry"
                    : tab === "investigations"
                      ? "Investigation Center"
                      : "Audit Trail"}
                <span className="heading-period">.</span>
              </h1>
              <p className="page-description">
                Monitor vacancy states. Identify discrepancies. Preserve evidence.
              </p>
            </div>
            <div className="heading-meta">
              <div className="meta-label">OPERATIONAL STATUS</div>
              <div className="meta-value">
                <span className="live-dot" />{" "}
                {error ? "DISCONNECTED" : loading ? "CONNECTING" : "MONITORING"}
              </div>
            </div>
          </div>

          {error && (
            <div className="error-banner">
              <strong>API CONNECTION ERROR</strong>
              <span>{error}</span>
              <button onClick={() => void loadData()}>Retry</button>
            </div>
          )}

          {notice && (
            <div className="notice-banner">
              {notice}
              <button onClick={() => setNotice("")}>Dismiss</button>
            </div>
          )}

          {tab === "overview" && (
            <>
              <div className="section-heading">
                <div>
                  <span className="section-index">01 /</span> SYSTEM OVERVIEW
                </div>
                <span className="section-note">LIVE API DATA</span>
              </div>

              <div className="metrics-grid">
                <Metric
                  label="TOTAL VACANCIES"
                  value={dashboard?.total_vacancies ?? 0}
                  detail="Registered records"
                  tone="tone-blue"
                />
                <Metric
                  label="ACTIVE REQUISITIONS"
                  value={dashboard?.active ?? 0}
                  detail="Employer status: active"
                  tone="tone-green"
                />
                <Metric
                  label="STATUS MISMATCHES"
                  value={dashboard?.mismatches ?? 0}
                  detail="Requires investigation"
                  tone="tone-red"
                />
                <Metric
                  label="STALE OBSERVATIONS"
                  value={dashboard?.stale ?? 0}
                  detail="Older than 7 days"
                  tone="tone-amber"
                />
              </div>

              <div className="overview-grid">
                <section className="panel registry-panel">
                  <div className="panel-heading">
                    <div>
                      <div className="panel-kicker">RECORD MONITOR</div>
                      <h2>Recent vacancy records</h2>
                    </div>
                    <button className="text-button" onClick={() => setTab("vacancies")}>
                      VIEW REGISTRY â†—
                    </button>
                  </div>

                  <div className="table-wrap">
                    <table>
                      <thead>
                        <tr>
                          <th>REFERENCE</th>
                          <th>POSITION</th>
                          <th>EMPLOYER STATUS</th>
                          <th>CLASSIFICATION</th>
                        </tr>
                      </thead>
                      <tbody>
                        {vacancies.slice(0, 5).map((vacancy) => (
                          <tr key={vacancy.id}>
                            <td className="code-cell">{vacancy.vacancy_code}</td>
                            <td>
                              <strong>{vacancy.job_title}</strong>
                              <span className="sub-cell">{vacancy.company_name}</span>
                            </td>
                            <td><Status value={vacancy.official_status} /></td>
                            <td><Status value={vacancy.classification} /></td>
                          </tr>
                        ))}
                        {!loading && vacancies.length === 0 && (
                          <tr><td colSpan={4} className="empty-cell">No vacancy records found.</td></tr>
                        )}
                      </tbody>
                    </table>
                  </div>
                </section>

                <section className="panel distribution-panel">
                  <div className="panel-heading">
                    <div>
                      <div className="panel-kicker">CLASSIFICATION</div>
                      <h2>Record distribution</h2>
                    </div>
                  </div>
                  <div className="distribution-list">
                    {[
                      ["Consistent", dashboard?.consistent ?? 0, "bar-green"],
                      ["Mismatch", dashboard?.mismatches ?? 0, "bar-red"],
                      ["Stale", dashboard?.stale ?? 0, "bar-amber"],
                      ["Unverified", dashboard?.unverified ?? 0, "bar-gray"],
                      ["Review", dashboard?.review ?? 0, "bar-blue"],
                    ].map(([label, value, style]) => {
                      const count = Number(value);
                      const total = dashboard?.total_vacancies || 1;
                      return (
                        <div className="distribution-row" key={String(label)}>
                          <div className="distribution-label">
                            <span>{label}</span><strong>{count}</strong>
                          </div>
                          <div className="bar-track">
                            <div
                              className={`bar-fill ${style}`}
                              style={{ width: `${(count / total) * 100}%` }}
                            />
                          </div>
                        </div>
                      );
                    })}
                  </div>
                  <div className="distribution-foot">
                    CLASSIFICATION IS EVIDENCE-BASED, NOT AN ACCUSATION.
                  </div>
                </section>
              </div>

              <div className="prototype-notice">
                <div className="notice-symbol">i</div>
                <div>
                  <strong>RESEARCH PROTOTYPE / DEMONSTRATION DATA</strong>
                  <p>
                    Records currently use demonstration data and manual status
                    updates. No live ATS or job-board integrations are connected.
                    A mismatch indicates conflicting recorded states, not proof
                    of employer intent.
                  </p>
                </div>
              </div>
            </>
          )}

          {tab === "vacancies" && (
            <section className="panel full-panel">
              <div className="panel-heading registry-toolbar">
                <div>
                  <div className="panel-kicker">RECORD MANAGEMENT</div>
                  <h2>All registered vacancies</h2>
                  <p className="panel-description">
                    Search and filter records by their current classification.
                  </p>
                </div>
                <div className="filter-controls">
                  <input
                    className="search-input"
                    placeholder="Search vacancy or employer..."
                    value={search}
                    onChange={(e) => setSearch(e.target.value)}
                  />
                  <select
                    className="filter-select"
                    value={filter}
                    onChange={(e) => setFilter(e.target.value)}
                  >
                    <option value="ALL">All classifications</option>
                    <option value="MISMATCH">Mismatch</option>
                    <option value="CONSISTENT">Consistent</option>
                    <option value="STALE">Stale</option>
                    <option value="UNVERIFIED">Unverified</option>
                    <option value="REVIEW">Review</option>
                  </select>
                </div>
              </div>
              <div className="table-wrap">
                <table>
                  <thead>
                    <tr>
                      <th>REFERENCE</th>
                      <th>JOB TITLE / EMPLOYER</th>
                      <th>OFFICIAL STATUS</th>
                      <th>LISTINGS</th>
                      <th>CLASSIFICATION</th>
                      <th>ACTION</th>
                    </tr>
                  </thead>
                  <tbody>
                    {filteredVacancies.map((vacancy) => (
                      <tr key={vacancy.id}>
                        <td className="code-cell">{vacancy.vacancy_code}</td>
                        <td>
                          <strong>{vacancy.job_title}</strong>
                          <span className="sub-cell">{vacancy.company_name}</span>
                        </td>
                        <td><Status value={vacancy.official_status} /></td>
                        <td>{vacancy.listing_count}</td>
                        <td><Status value={vacancy.classification} /></td>
                        <td>
                          <button
                            className="row-action"
                            onClick={() => {
                              setSelected(vacancy.id);
                              setNewStatus(vacancy.official_status);
                              setNotice("");
                            }}
                          >
                            INVESTIGATE â†—
                          </button>
                        </td>
                      </tr>
                    ))}
                    {filteredVacancies.length === 0 && (
                      <tr><td colSpan={6} className="empty-cell">No matching records.</td></tr>
                    )}
                  </tbody>
                </table>
              </div>

              {selectedVacancy && (
                <div className="detail-panel">
                  <div className="panel-heading">
                    <div>
                      <div className="panel-kicker">RECORD DETAILS / {selectedVacancy.vacancy_code}</div>
                      <h2>{selectedVacancy.job_title}</h2>
                      <p className="panel-description">{selectedVacancy.company_name}</p>
                    </div>
                    <button className="close-button" onClick={() => setSelected(null)}>CLOSE Ã—</button>
                  </div>

                  <div className="detail-grid">
                    <div className="detail-block">
                      <span className="detail-label">EMPLOYER-RECORDED STATUS</span>
                      <Status value={selectedVacancy.official_status} />
                    </div>
                    <div className="detail-block">
                      <span className="detail-label">SYSTEM CLASSIFICATION</span>
                      <Status value={selectedVacancy.classification} />
                    </div>
                    <div className="detail-block">
                      <span className="detail-label">SOURCE</span>
                      <strong>{selectedVacancy.source_name}</strong>
                    </div>
                  </div>

                  <div className="panel-kicker listing-kicker">PUBLIC LISTING OBSERVATIONS</div>
                  {selectedListings.length === 0 ? (
                    <p className="empty-cell">No listing observations recorded.</p>
                  ) : (
                    <div className="observation-list">
                      {selectedListings.map((listing) => (
                        <div className="observation-row" key={listing.id}>
                          <div>
                            <strong>{listing.platform}</strong>
                            <span className="sub-cell">{listing.notes || "No additional notes."}</span>
                          </div>
                          <Status value={listing.public_status} />
                        </div>
                      ))}
                    </div>
                  )}

                  <div className="update-box">
                    <div className="panel-kicker">MANUAL STATUS UPDATE</div>
                    <p className="panel-description">
                      Record an employer-authorized status update and its evidence.
                    </p>
                    <div className="update-fields">
                      <select
                        className="filter-select"
                        value={newStatus}
                        onChange={(e) => setNewStatus(e.target.value)}
                      >
                        <option value="ACTIVE">ACTIVE</option>
                        <option value="PAUSED">PAUSED</option>
                        <option value="FILLED">FILLED</option>
                        <option value="CANCELLED">CANCELLED</option>
                        <option value="UNKNOWN">UNKNOWN</option>
                      </select>
                      <input
                        className="search-input evidence-input"
                        placeholder="Evidence note or source reference..."
                        value={evidence}
                        onChange={(e) => setEvidence(e.target.value)}
                      />
                      <button className="primary-button" onClick={() => void updateStatus()} disabled={saving}>
                        {saving ? "SAVING..." : "SAVE STATUS UPDATE"}
                      </button>
                    </div>
                  </div>
                </div>
              )}
            </section>
          )}

          {tab === "investigations" && (
            <section className="panel full-panel">
              <div className="panel-heading">
                <div>
                  <div className="panel-kicker">EVIDENCE RECONCILIATION</div>
                  <h2>Investigation queue</h2>
                  <p className="panel-description">
                    Review recorded differences between employer status and public listings.
                  </p>
                </div>
              </div>
              <div className="investigation-list">
                {listings.map((listing) => (
                  <div className="investigation-card" key={listing.id}>
                    <div className="investigation-top">
                      <span className="code-cell">{listing.vacancy_code}</span>
                      <Status value={listing.classification} />
                    </div>
                    <h3>{listing.job_title}</h3>
                    <p>{listing.company_name} Â· {listing.platform}</p>
                    <div className="comparison-row">
                      <div>
                        <span className="detail-label">PUBLIC LISTING STATUS</span>
                        <Status value={listing.public_status} />
                      </div>
                      <div>
                        <span className="detail-label">RECORD REFERENCE</span>
                        <strong>{listing.vacancy_code}</strong>
                      </div>
                    </div>
                    <p className="investigation-note">
                      {listing.notes || "No evidence note recorded."}
                    </p>
                    <button
                      className="row-action"
                      onClick={() => {
                        setSelected(listing.vacancy_id);
                        setNewStatus(
                          vacancies.find((v) => v.id === listing.vacancy_id)?.official_status || "UNKNOWN"
                        );
                        setTab("vacancies");
                      }}
                    >
                      OPEN VACANCY RECORD â†—
                    </button>
                  </div>
                ))}
                {listings.length === 0 && (
                  <div className="empty-cell">No listing observations available.</div>
                )}
              </div>
            </section>
          )}

          {tab === "audit" && (
            <section className="panel full-panel">
              <div className="panel-heading">
                <div>
                  <div className="panel-kicker">SYSTEM ACTIVITY</div>
                  <h2>Audit trail</h2>
                  <p className="panel-description">
                    Recorded actions within this prototype.
                  </p>
                </div>
              </div>
              <div className="audit-list">
                {audit.map((entry) => (
                  <div className="audit-row" key={entry.id}>
                    <div className="audit-marker" />
                    <div className="audit-content">
                      <strong>{entry.action.replaceAll("_", " ")}</strong>
                      <span>{entry.details || "No additional details."}</span>
                      <small>{entry.entity_type} #{entry.entity_id ?? "N/A"}</small>
                    </div>
                    <time>{new Date(entry.created_at).toLocaleString()}</time>
                  </div>
                ))}
                {audit.length === 0 && (
                  <div className="empty-cell">No audit activity recorded yet.</div>
                )}
              </div>
            </section>
          )}

          <footer className="page-footer">
            <span>VACANCY TRUTH LAYER <span className="footer-separator">/</span> RESEARCH PROTOTYPE</span>
            <span>STATUS PROVENANCE OVER ASSUMPTION.</span>
          </footer>
        </div>
      </section>
    </main>
  );
}
