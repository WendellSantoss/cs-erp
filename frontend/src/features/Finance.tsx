import { useCallback, useEffect, useState, type FormEvent } from "react";
import { ArrowDownCircle, ArrowUpCircle, Filter, RefreshCw, Search, Wallet } from "lucide-react";
import { api } from "../services/api";

type FinanceSummary = { a_pagar: string; a_receber: string; pago: string; recebido: string; em_aberto: number };
type FinancialAccount = { id: number; code: string; name: string; kind: string; active: boolean };
type FinancialEntry = {
  id: number;
  account_id: number | null;
  entry_type: "pagar" | "receber";
  description: string;
  category: string;
  partner_name: string | null;
  document_number: string | null;
  issue_date: string;
  due_date: string;
  amount: string;
  status: "aberto" | "pago" | "recebido" | "cancelado";
  settled_at: string | null;
};

const formatCurrency = (value: string | number) =>
  Number(value).toLocaleString("en-US", { style: "currency", currency: "BRL" });
const today = () => new Date().toISOString().slice(0, 10);

export default function FinancePanel() {
  const [summary, setSummary] = useState<FinanceSummary | null>(null);
  const [accounts, setAccounts] = useState<FinancialAccount[]>([]);
  const [entries, setEntries] = useState<FinancialEntry[]>([]);
  const [typeFilter, setTypeFilter] = useState<"all" | "pagar" | "receber">("all");
  const [statusFilter, setStatusFilter] = useState("all");
  const [search, setSearch] = useState("");
  const [formOpen, setFormOpen] = useState(false);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");

  const load = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const [summaryResult, accountResult, entryResult] = await Promise.all([
        api<FinanceSummary>("/finance/summary"),
        api<FinancialAccount[]>("/finance/accounts"),
        api<FinancialEntry[]>("/finance/entries?limit=200")
      ]);
      setSummary(summaryResult);
      setAccounts(accountResult);
      setEntries(entryResult);
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Unable to load financial data.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { void load(); }, [load]);

  async function save(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setSaving(true);
    setError("");
    setNotice("");
    const formData = new FormData(event.currentTarget);
    const accountId = String(formData.get("account_id") || "");
    const payload = {
      account_id: accountId ? Number(accountId) : null,
      entry_type: String(formData.get("entry_type")),
      description: String(formData.get("description")),
      category: String(formData.get("category")),
      partner_name: String(formData.get("partner_name") || "") || null,
      document_number: String(formData.get("document_number") || "") || null,
      issue_date: String(formData.get("issue_date")),
      due_date: String(formData.get("due_date")),
      amount: String(formData.get("amount")),
      notes: String(formData.get("notes") || "") || null
    };

    try {
      await api("/finance/entries", { method: "POST", body: JSON.stringify(payload) });
      setFormOpen(false);
      setNotice("Financial entry created.");
      await load();
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Unable to save the entry.");
    } finally {
      setSaving(false);
    }
  }

  async function settle(entry: FinancialEntry) {
    setError("");
    setNotice("");
    try {
      await api(`/finance/entries/${entry.id}/settle`, {
        method: "POST",
        body: JSON.stringify({ settled_at: today() })
      });
      setNotice(entry.entry_type === "pagar" ? "Payment recorded." : "Receipt recorded.");
      await load();
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Unable to settle the entry.");
    }
  }

  const visibleEntries = entries.filter(entry =>
    (typeFilter === "all" || entry.entry_type === typeFilter) &&
    (statusFilter === "all" || entry.status === statusFilter) &&
    `${entry.description} ${entry.category} ${entry.partner_name || ""} ${entry.document_number || ""}`
      .toLocaleLowerCase("en-US").includes(search.toLocaleLowerCase("en-US"))
  );

  return (
    <section className="finance-workspace">
      <div className="workspace-heading">
        <div><span className="eyebrow">FINANCIAL CONTROL</span><h2>Accounts and transactions</h2><p>Track obligations, receipts, and financial settlements.</p></div>
        <div className="finance-actions">
          <button className="secondary-button" onClick={() => void load()} disabled={loading}><RefreshCw size={15} /> Refresh</button>
          <button className="primary-button compact" onClick={() => setFormOpen(value => !value)}>New entry</button>
        </div>
      </div>

      {error && <div className="alert-error" role="alert">{error}</div>}
      {notice && <div className="finance-success" role="status">{notice}</div>}

      <div className="stats-grid finance-stats">
        <article><span><ArrowDownCircle size={15} /> Total outstanding payable</span><strong>{summary ? formatCurrency(summary.a_pagar) : "—"}</strong><small>Outstanding obligations</small></article>
        <article><span><ArrowUpCircle size={15} /> Total outstanding receivable</span><strong>{summary ? formatCurrency(summary.a_receber) : "—"}</strong><small>Receivables</small></article>
        <article><span><Wallet size={15} /> Open entries</span><strong>{summary?.em_aberto ?? "—"}</strong><small>{accounts.length} financial accounts registered</small></article>
      </div>

      {formOpen && <form className="data-form finance-form" onSubmit={save}>
        <h3>New financial entry</h3>
        <label>Entry type<select name="entry_type" defaultValue="pagar"><option value="pagar">Accounts payable</option><option value="receber">Accounts receivable</option></select></label>
        <label>Description<input name="description" required minLength={2} maxLength={180} placeholder="e.g. Electricity bill" /></label>
        <label>Category<input name="category" required minLength={2} maxLength={80} placeholder="e.g. Administrative expenses" /></label>
        <label>Financial account<select name="account_id" defaultValue=""><option value="">No linked account</option>{accounts.filter(account => account.active).map(account => <option key={account.id} value={account.id}>{account.code} — {account.name}</option>)}</select></label>
        <label>Customer or supplier<input name="partner_name" maxLength={180} /></label>
        <label>Document number<input name="document_number" maxLength={48} /></label>
        <label>Issue date<input name="issue_date" type="date" defaultValue={today()} required /></label>
        <label>Due date<input name="due_date" type="date" defaultValue={today()} required /></label>
        <label>Amount (BRL)<input name="amount" type="number" min="0.01" step="0.01" required placeholder="0.00" /></label>
        <label className="wide-field">Notes<textarea name="notes" rows={2} /></label>
        <div className="form-actions"><button type="button" className="secondary-button" onClick={() => setFormOpen(false)}>Cancel</button><button className="primary-button" disabled={saving}>{saving ? "Saving..." : "Save entry"}</button></div>
      </form>}

      <div className="finance-list-head">
        <div><h3>Financial transactions</h3><p>Latest entries recorded for the company.</p></div>
        <div className="finance-filter-tools">
          <label className="finance-status-filter"><Filter size={14} /><select aria-label="Filter by status" value={statusFilter} onChange={event => setStatusFilter(event.target.value)}>
            <option value="all">All statuses</option><option value="aberto">Open</option><option value="pago">Paid</option><option value="recebido">Received</option><option value="cancelado">Cancelled</option>
          </select></label>
          <div className="search-box"><Search size={15} /><input aria-label="Search entries" placeholder="Search by description, partner, or document..." value={search} onChange={event => setSearch(event.target.value)} /></div>
          <div className="workspace-tabs" aria-label="Filter entries">
            <button className={typeFilter === "all" ? "active" : ""} onClick={() => setTypeFilter("all")}>All</button>
            <button className={typeFilter === "pagar" ? "active" : ""} onClick={() => setTypeFilter("pagar")}>Payable</button>
            <button className={typeFilter === "receber" ? "active" : ""} onClick={() => setTypeFilter("receber")}>Receivable</button>
          </div>
        </div>
      </div>

      {loading ? <div className="empty-state">Loading transactions...</div> :
        <div className="data-table"><table><thead><tr><th>Description</th><th>Category</th><th>Partner</th><th>Due date</th><th>Amount</th><th>Status</th><th>Action</th></tr></thead>
          <tbody>{visibleEntries.map(entry => <tr key={entry.id}>
            <td><strong>{entry.description}</strong><small className="cell-muted">{entry.document_number || (entry.entry_type === "pagar" ? "Accounts payable" : "Accounts receivable")}</small></td>
            <td>{entry.category}</td><td>{entry.partner_name || "—"}</td>
            <td>{new Date(`${entry.due_date}T12:00:00`).toLocaleDateString("en-US")}</td>
            <td><strong>{formatCurrency(entry.amount)}</strong></td>
            <td><span className={entry.status === "aberto" ? "status-inactive" : "status-active"}>{({ aberto: "Open", pago: "Paid", recebido: "Received", cancelado: "Cancelled" } as Record<string, string>)[entry.status]}</span></td>
            <td>{entry.status === "aberto" ? <button className="text-button" onClick={() => void settle(entry)}>{entry.entry_type === "pagar" ? "Record payment" : "Record receipt"}</button> : "—"}</td>
          </tr>)}</tbody></table>
          {!visibleEntries.length && <div className="empty-state">No entries match the selected filters.</div>}
        </div>
      }
      <p className="workspace-note">Entries are stored in the finance module and isolated by company. Settlement records the settlement date and prevents the same entry from being settled twice.</p>
    </section>
  );
}
