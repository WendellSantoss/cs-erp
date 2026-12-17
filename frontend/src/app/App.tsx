import { useEffect, useState, type FormEvent } from "react";
import {
  Activity, Boxes, Building2, BriefcaseBusiness, ChartNoAxesCombined,
  Factory, Leaf, LogOut, Menu, Plus, Search, ShoppingCart, Users, Wallet, X
} from "lucide-react";
import ERPWorkspace from "../features/ERPWorkspace";
import { api, setToken, type Branch, type Company, type User } from "../services/api";

type Screen = "dashboard" | "users" | "branches" | "modules" | "workspace";

const roleLabels: Record<string, string> = { administrador: "Administrator", operador: "Operator", estoque: "Inventory", compras: "Purchasing", vendas: "Sales", financeiro: "Finance", auditor: "Auditor", gestor: "Manager" };

const modules = [
  { name: "Finance", description: "Accounts payable and receivable, cash, banking, and cash flow.", icon: Wallet },
  { name: "Inventory", description: "Products, warehouses, movements, and stocktakes.", icon: Boxes },
  { name: "Purchasing and sales", description: "Suppliers, customers, quotations, orders, and billing.", icon: ShoppingCart },
  { name: "Agriculture", description: "Farms, plots, crop cycles, crops, and field activities.", icon: Leaf },
  { name: "Manufacturing", description: "Production orders, materials, consumption, and production records.", icon: Factory },
  { name: "Operations", description: "Teams, tasks, assets, maintenance, and indicators.", icon: Activity }
];

function Login({ onLogin }: { onLogin: (email: string, password: string) => Promise<void> }) {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);

  async function submit(event: FormEvent) {
    event.preventDefault();
    setError("");
    setLoading(true);
    try {
      await onLogin(email, password);
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Sign-in failed.");
    } finally {
      setLoading(false);
    }
  }

  return (
    <main className="login-shell">
      <section className="login-brand">
        <div className="brand">
          <span className="brand-mark">CS</span>
          <div><strong>CS-ERP</strong><small>Integrated enterprise management</small></div>
        </div>
        <div className="login-copy">
          <span className="eyebrow">MANAGEMENT PLATFORM</span>
          <h1>A complete view of your operations.</h1>
          <p>Organize teams, business units, and processes on a platform built to grow with your company.</p>
        </div>
        <span className="login-foot">CS-ERP · Enterprise platform</span>
      </section>
      <section className="login-panel">
        <form className="login-form" onSubmit={submit}>
          <span className="eyebrow">SYSTEM ACCESS</span>
          <h2>Sign in to your account</h2>
          <p>Enter your credentials to continue.</p>
          <label>Email<input type="email" value={email} onChange={event => setEmail(event.target.value)} placeholder="you@company.com" autoComplete="username" required /></label>
          <label>Password<input type="password" value={password} onChange={event => setPassword(event.target.value)} placeholder="Your password" autoComplete="current-password" required /></label>
          {error && <div className="form-error">{error}</div>}
          <button className="primary-button" disabled={loading}>{loading ? "Signing in..." : "Sign in"}</button>
          <small>Initial access is created by the installation administrator.</small>
        </form>
      </section>
    </main>
  );
}

export default function App() {
  const [authenticated, setAuthenticated] = useState(Boolean(sessionStorage.getItem("cs_erp_token")));
  const [user, setUser] = useState<User | null>(null);
  const [company, setCompany] = useState<Company | null>(null);
  const [screen, setScreen] = useState<Screen>("dashboard");
  const [users, setUsers] = useState<User[]>([]);
  const [branches, setBranches] = useState<Branch[]>([]);
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const [menuOpen, setMenuOpen] = useState(false);
  const [search, setSearch] = useState("");
  const [formOpen, setFormOpen] = useState(false);

  async function login(email: string, password: string) {
    const result = await api<{ access_token: string }>("/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password })
    });
    setToken(result.access_token);
    setAuthenticated(true);
  }

  function signOut() {
    setToken(null);
    setAuthenticated(false);
    setUser(null);
    setCompany(null);
  }

  useEffect(() => {
    if (!authenticated) return;
    Promise.all([api<User>("/auth/me"), api<Company>("/companies/current")])
      .then(([currentUser, currentCompany]) => {
        setUser(currentUser);
        setCompany(currentCompany);
      })
      .catch(signOut);
  }, [authenticated]);

  async function load() {
    setLoading(true);
    setError("");
    try {
      if (screen === "users") setUsers(await api<User[]>("/users"));
      if (screen === "branches" || screen === "dashboard") setBranches(await api<Branch[]>("/branches"));
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Failed to load data.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => {
    if (authenticated && user) void load();
  }, [screen, authenticated, user?.id]);

  async function save(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    const formData = new FormData(event.currentTarget);
    const isUser = screen === "users";
    const payload = isUser
      ? { name: formData.get("name"), email: formData.get("email"), password: formData.get("password"), role: "operador" }
      : { name: formData.get("name"), code: formData.get("code"), city: formData.get("city") || null, state: formData.get("state") || null };

    try {
      await api(isUser ? "/users" : "/branches", { method: "POST", body: JSON.stringify(payload) });
      setFormOpen(false);
      await load();
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Unable to save the record.");
    }
  }

  if (!authenticated) return <Login onLogin={login} />;

  const firstName = user?.name.split(" ")[0] ?? "User";
  const navigation = [
    { id: "dashboard" as Screen, label: "Overview", icon: ChartNoAxesCombined },
    { id: "users" as Screen, label: "Users", icon: Users },
    { id: "branches" as Screen, label: "Branches", icon: Building2 },
    { id: "modules" as Screen, label: "System modules", icon: Boxes },
    { id: "workspace" as Screen, label: "Operations center", icon: BriefcaseBusiness }
  ];
  const pageTitle = navigation.find(item => item.id === screen)?.label ?? "Overview";

  return (
    <main className="app-shell">
      <aside className={`sidebar ${menuOpen ? "open" : ""}`}>
        <div className="brand">
          <span className="brand-mark">CS</span>
          <div><strong>CS-ERP</strong><small>Integrated management</small></div>
          <button className="close-menu" onClick={() => setMenuOpen(false)} aria-label="Close menu"><X size={18} /></button>
        </div>
        <div className="company-switch">
          <span className="company-avatar">{company?.name.slice(0, 1) ?? "C"}</span>
          <div><strong>{company?.name ?? "Company"}</strong><small>Business workspace</small></div>
        </div>
        <span className="nav-caption">WORKSPACES</span>
        <nav>
          {navigation.map(item => <button key={item.id} className={screen === item.id ? "active" : ""} onClick={() => { setScreen(item.id); setMenuOpen(false); setFormOpen(false); }}>
            <item.icon size={18} />{item.label}
          </button>)}
        </nav>
        <div className="sidebar-bottom">
          <button onClick={signOut}><LogOut size={17} /> Sign out</button>
          <small>CS-ERP · Version 0.2.0</small>
        </div>
      </aside>
      {menuOpen && <button className="menu-backdrop" onClick={() => setMenuOpen(false)} aria-label="Close menu" />}
      <section className="main-area">
        <header className="topbar">
          <div className="topbar-left">
            <button className="mobile-menu" onClick={() => setMenuOpen(true)} aria-label="Open menu"><Menu /></button>
            <div><span className="eyebrow">ENTERPRISE PLATFORM</span><h1>{pageTitle}</h1></div>
          </div>
          <div className="user-menu">
            <span className="user-avatar">{firstName.slice(0, 1).toUpperCase()}</span>
            <div><strong>{user?.name ?? "Loading"}</strong><small>{user?.roles.map(role => roleLabels[role] || role).join(", ")}</small></div>
          </div>
        </header>
        <div className="page-content">
          {error && <div className="alert-error">{error}</div>}
          {screen === "workspace" && <ERPWorkspace />}

          {screen === "dashboard" && <>
            <section className="welcome">
              <div><span className="eyebrow">DASHBOARD</span><h2>Hello, {firstName}. Welcome back.</h2><p>Monitor your company's structure and manage platform access.</p></div>
              <div className="welcome-symbol">CS</div>
            </section>
            <div className="stats-grid">
              <article><span>Active company</span><strong>{company?.active ? "Yes" : "No"}</strong><small>{company?.slug}</small></article>
              <article><span>Your role</span><strong>{user?.roles[0] ? (roleLabels[user.roles[0]] || user.roles[0]) : "User"}</strong><small>Permissions linked to your account</small></article>
              <article><span>Registered branches</span><strong>{branches.length}</strong><small>Branches in this organization</small></article>
            </div>
            <div className="section-title"><div><h2>System areas</h2><p>Modules planned for integrated management.</p></div><button className="text-button" onClick={() => setScreen("modules")}>View all modules</button></div>
            <div className="module-grid">{modules.slice(0, 3).map(item => <article className="module-card" key={item.name}><div className="module-icon"><item.icon size={21} /></div><span className="module-tag">Planned</span><h3>{item.name}</h3><p>{item.description}</p></article>)}</div>
          </>}

          {screen === "modules" && <>
            <div className="section-title"><div><h2>System modules</h2><p>Planned functional structure for CS-ERP.</p></div></div>
            <div className="module-grid">{modules.map(item => <article className="module-card" key={item.name}><div className="module-icon"><item.icon size={21} /></div><span className="module-tag">Planned</span><h3>{item.name}</h3><p>{item.description}</p></article>)}</div>
          </>}

          {(screen === "users" || screen === "branches") && <>
            <div className="section-title">
              <div><h2>{screen === "users" ? "Team and access" : "Company branches"}</h2><p>{screen === "users" ? "Manage users associated with your organization." : "View and register company branches."}</p></div>
              <button className="primary-button compact" onClick={() => setFormOpen(!formOpen)}><Plus size={16} /> New {screen === "users" ? "user" : "branch"}</button>
            </div>
            {formOpen && <form className="data-form" onSubmit={save}>
              <h3>New {screen === "users" ? "user" : "branch record"}</h3>
              <label>Name<input name="name" required minLength={2} /></label>
              {screen === "users" ? <>
                <label>Email<input name="email" type="email" required /></label>
                <label>Initial password<input name="password" type="password" minLength={12} required /><small>At least 12 characters.</small></label>
              </> : <>
                <label>Code<input name="code" required pattern="[A-Za-z0-9_-]+" /></label>
                <label>City<input name="city" /></label>
                <label>State<input name="state" maxLength={2} /></label>
              </>}
              <div className="form-actions"><button type="button" className="secondary-button" onClick={() => setFormOpen(false)}>Cancel</button><button className="primary-button">Save information</button></div>
            </form>}
            <div className="table-toolbar">
              <div className="search-box"><Search size={17} /><input placeholder="Search records..." value={search} onChange={event => setSearch(event.target.value)} /></div>
              <span>{screen === "users" ? users.length : branches.length} records</span>
            </div>
            {loading ? <div className="empty-state">Loading records...</div> : <div className="data-table">
              <table>
                <thead>{screen === "users" ? <tr><th>User</th><th>Email</th><th>Role</th><th>Status</th></tr> : <tr><th>Branch</th><th>Code</th><th>Location</th><th>Status</th></tr>}</thead>
                <tbody>{screen === "users"
                  ? users.filter(item => (item.name + item.email).toLowerCase().includes(search.toLowerCase())).map(item => <tr key={item.id}><td><strong>{item.name}</strong></td><td>{item.email}</td><td>{item.roles.map(role => roleLabels[role] || role).join(", ")}</td><td><span className={item.active ? "status-active" : "status-inactive"}>{item.active ? "Active" : "Inactive"}</span></td></tr>)
                  : branches.filter(item => (item.name + item.code + (item.city ?? "")).toLowerCase().includes(search.toLowerCase())).map(item => <tr key={item.id}><td><strong>{item.name}</strong></td><td>{item.code}</td><td>{[item.city, item.state].filter(Boolean).join(" / ") || "—"}</td><td><span className={item.active ? "status-active" : "status-inactive"}>{item.active ? "Active" : "Inactive"}</span></td></tr>)}
                </tbody>
              </table>
              {!loading && (screen === "users" ? users.length === 0 : branches.length === 0) && <div className="empty-state">No records found.</div>}
            </div>}
          </>}
        </div>
      </section>
    </main>
  );
}
