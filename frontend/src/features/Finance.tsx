import { useCallback, useEffect, useState, type FormEvent } from "react";
import { ArrowDownCircle, ArrowUpCircle, CheckCircle2, Filter, RefreshCw, Search, Wallet } from "lucide-react";
import { api } from "../services/api";

type Resumo = { a_pagar: string; a_receber: string; pago: string; recebido: string; em_aberto: number };
type Conta = { id: number; code: string; name: string; kind: string; active: boolean };
type Lancamento = {
  id: number; account_id: number | null; entry_type: "pagar" | "receber";
  description: string; category: string; partner_name: string | null;
  document_number: string | null; issue_date: string; due_date: string;
  amount: string; status: "aberto" | "pago" | "recebido" | "cancelado";
  settled_at: string | null;
};

const moeda = (value: string | number) => Number(value).toLocaleString("en-US", { style: "currency", currency: "BRL" });
const hoje = () => new Date().toISOString().slice(0, 10);

export default function Finance() {
  const [resumo, setResumo] = useState<Resumo | null>(null);
  const [contas, setContas] = useState<Conta[]>([]);
  const [lancamentos, setLancamentos] = useState<Lancamento[]>([]);
  const [filtro, setFiltro] = useState<"todos" | "pagar" | "receber">("todos");
  const [situacao,setSituacao]=useState("todas");
  const [busca,setBusca]=useState("");
  const [formulario, setFormulario] = useState(false);
  const [carregando, setLoading] = useState(true);
  const [salvando, setSaving] = useState(false);
  const [erro, setErro] = useState("");
  const [mensagem, setMensagem] = useState("");

  const carregar = useCallback(async () => {
    setLoading(true);
    setErro("");
    try {
      const [r, c, l] = await Promise.all([
        api<Resumo>("/finance/summary"),
        api<Conta[]>("/finance/accounts"),
        api<Lancamento[]>("/finance/entries?limit=200")
      ]);
      setResumo(r);
      setContas(c);
      setLancamentos(l);
    } catch (e) {
      setErro(e instanceof Error ? e.message : "No foi possível carregar o financeiro.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { void carregar(); }, [carregar]);

  async function salvar(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setSaving(true);
    setErro("");
    setMensagem("");
    const dados = new FormData(event.currentTarget);
    const account = String(dados.get("account_id") || "");
    const payload = {
      account_id: account ? Number(account) : null,
      entry_type: String(dados.get("entry_type")),
      description: String(dados.get("description")),
      category: String(dados.get("category")),
      partner_name: String(dados.get("partner_name") || "") || null,
      document_number: String(dados.get("document_number") || "") || null,
      issue_date: String(dados.get("issue_date")),
      due_date: String(dados.get("due_date")),
      amount: String(dados.get("amount")),
      notes: String(dados.get("notes") || "") || null
    };
    try {
      await api("/finance/entries", { method: "POST", body: JSON.stringify(payload) });
      setFormulario(false);
      setMensagem("Financial entry created.");
      await carregar();
    } catch (e) {
      setErro(e instanceof Error ? e.message : "Unable to save o lançamento.");
    } finally {
      setSaving(false);
    }
  }

  async function baixar(item: Lancamento) {
    setErro("");
    setMensagem("");
    try {
      await api(`/finance/entries/${item.id}/settle`, {
        method: "POST", body: JSON.stringify({ settled_at: hoje() })
      });
      setMensagem(item.entry_type === "pagar" ? "Payment recorded." : "Receipt recorded.");
      await carregar();
    } catch (e) {
      setErro(e instanceof Error ? e.message : "No foi possível baixar o lançamento.");
    }
  }

  const visiveis = lancamentos.filter(item => (filtro === "todos" || item.entry_type === filtro) && (situacao === "todas" || item.status === situacao) && `${item.description} ${item.category} ${item.partner_name||""} ${item.document_number||""}`.toLocaleLowerCase("en-US").includes(busca.toLocaleLowerCase("en-US")));

  return <section className="finance-workspace">
    <div className="workspace-heading">
      <div><span className="eyebrow">FINANCIAL CONTROL</span><h2>Accounts and transactions</h2><p>Track obligations, receipts, and financial settlements.</p></div>
      <div className="finance-actions">
        <button className="secondary-button" onClick={() => void carregar()} disabled={carregando}><RefreshCw size={15}/> Refresh</button>
        <button className="primary-button compact" onClick={() => setFormulario(value => !value)}>New entry</button>
      </div>
    </div>

    {erro && <div className="alert-error" role="alert">{erro}</div>}
    {mensagem && <div className="finance-success" role="status">{mensagem}</div>}

    <div className="stats-grid finance-stats">
      <article><span><ArrowDownCircle size={15}/> Total outstanding payable</span><strong>{resumo ? moeda(resumo.a_pagar) : "—"}</strong><small>Outstanding obligations</small></article>
      <article><span><ArrowUpCircle size={15}/> Total outstanding receivable</span><strong>{resumo ? moeda(resumo.a_receber) : "—"}</strong><small>Receivables</small></article>
      <article><span><Wallet size={15}/> Open entries</span><strong>{resumo?.em_aberto ?? "—"}</strong><small>{contas.length} financial accounts registered</small></article>
    </div>

    {formulario && <form className="data-form finance-form" onSubmit={salvar}>
      <h3>New entry financeiro</h3>
      <label>Entry type<select name="entry_type" defaultValue="pagar"><option value="pagar">Accounts payable</option><option value="receber">Accounts receivable</option></select></label>
      <label>Description<input name="description" required minLength={2} maxLength={180} placeholder="e.g. Electricity bill"/></label>
      <label>Category<input name="category" required minLength={2} maxLength={80} placeholder="e.g. Administrative expenses"/></label>
      <label>Financial account<select name="account_id" defaultValue=""><option value="">No linked account</option>{contas.filter(c => c.active).map(c => <option key={c.id} value={c.id}>{c.code} — {c.name}</option>)}</select></label>
      <label>Customer or supplier<input name="partner_name" maxLength={180}/></label>
      <label>Document number<input name="document_number" maxLength={48}/></label>
      <label>Issue date<input name="issue_date" type="date" defaultValue={hoje()} required/></label>
      <label>Due date<input name="due_date" type="date" defaultValue={hoje()} required/></label>
      <label>Amount (BRL)<input name="amount" type="number" min="0.01" step="0.01" required placeholder="0,00"/></label>
      <label className="wide-field">Notes<textarea name="notes" rows={2}/></label>
      <div className="form-actions"><button type="button" className="secondary-button" onClick={() => setFormulario(false)}>Cancel</button><button className="primary-button" disabled={salvando}>{salvando ? "Saving..." : "Save lançamento"}</button></div>
    </form>}

    <div className="finance-list-head">
      <div><h3>Movements financeiras</h3><p>Latest entries recorded for the company.</p></div>
      <div className="finance-filter-tools"><label className="finance-status-filter"><Filter size={14}/><select aria-label="Filter by status" value={situacao} onChange={e=>setSituacao(e.target.value)}><option value="todas">All statuses</option><option value="aberto">Open</option><option value="pago">Paid</option><option value="recebido">Received</option><option value="cancelado">Cancelled</option></select></label><div className="search-box"><Search size={15}/><input aria-label="Search entries" placeholder="Search by description, partner, or document..." value={busca} onChange={e=>setBusca(e.target.value)}/></div><div className="workspace-tabs" aria-label="Filtrar lançamentos">
        <button className={filtro === "todos" ? "active" : ""} onClick={() => setFiltro("todos")}>All</button>
        <button className={filtro === "pagar" ? "active" : ""} onClick={() => setFiltro("pagar")}>Payable</button>
        <button className={filtro === "receber" ? "active" : ""} onClick={() => setFiltro("receber")}>Receivable</button>
      </div>
      </div>
    </div>

    {carregando ? <div className="empty-state">Loading movimentações...</div> :
      <div className="data-table"><table><thead><tr><th>Description</th><th>Category</th><th>Partner</th><th>Due date</th><th>Amount</th><th>Status</th><th>Action</th></tr></thead>
        <tbody>{visiveis.map(item => <tr key={item.id}>
          <td><strong>{item.description}</strong><small className="cell-muted">{item.document_number || (item.entry_type === "pagar" ? "Accounts payable" : "Accounts receivable")}</small></td>
          <td>{item.category}</td><td>{item.partner_name || "—"}</td>
          <td>{new Date(`${item.due_date}T12:00:00`).toLocaleDateString("en-US")}</td>
          <td><strong>{moeda(item.amount)}</strong></td>
          <td><span className={item.status === "aberto" ? "status-inactive" : "status-active"}>{item.status}</span></td>
          <td>{item.status === "aberto" ? <button className="text-button" onClick={() => void baixar(item)}>{item.entry_type === "pagar" ? "Record payment" : "Record receipt"}</button> : "—"}</td>
        </tr>)}</tbody></table>
        {!visiveis.length && <div className="empty-state">No entries found for this filter.</div>}
      </div>
    }
    <p className="workspace-note">Entries are stored in the finance module and isolated by company. Settlement records the settlement date and prevents the same entry from being settled twice.</p>
  </section>;
}
