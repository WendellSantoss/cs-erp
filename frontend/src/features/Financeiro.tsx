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

const moeda = (value: string | number) => Number(value).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
const hoje = () => new Date().toISOString().slice(0, 10);

export default function Financeiro() {
  const [resumo, setResumo] = useState<Resumo | null>(null);
  const [contas, setContas] = useState<Conta[]>([]);
  const [lancamentos, setLancamentos] = useState<Lancamento[]>([]);
  const [filtro, setFiltro] = useState<"todos" | "pagar" | "receber">("todos");
  const [situacao,setSituacao]=useState("todas");
  const [busca,setBusca]=useState("");
  const [formulario, setFormulario] = useState(false);
  const [carregando, setCarregando] = useState(true);
  const [salvando, setSalvando] = useState(false);
  const [erro, setErro] = useState("");
  const [mensagem, setMensagem] = useState("");

  const carregar = useCallback(async () => {
    setCarregando(true);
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
      setErro(e instanceof Error ? e.message : "Não foi possível carregar o financeiro.");
    } finally {
      setCarregando(false);
    }
  }, []);

  useEffect(() => { void carregar(); }, [carregar]);

  async function salvar(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setSalvando(true);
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
      setMensagem("Lançamento financeiro cadastrado.");
      await carregar();
    } catch (e) {
      setErro(e instanceof Error ? e.message : "Não foi possível salvar o lançamento.");
    } finally {
      setSalvando(false);
    }
  }

  async function baixar(item: Lancamento) {
    setErro("");
    setMensagem("");
    try {
      await api(`/finance/entries/${item.id}/settle`, {
        method: "POST", body: JSON.stringify({ settled_at: hoje() })
      });
      setMensagem(item.entry_type === "pagar" ? "Pagamento registrado." : "Recebimento registrado.");
      await carregar();
    } catch (e) {
      setErro(e instanceof Error ? e.message : "Não foi possível baixar o lançamento.");
    }
  }

  const visiveis = lancamentos.filter(item => (filtro === "todos" || item.entry_type === filtro) && (situacao === "todas" || item.status === situacao) && `${item.description} ${item.category} ${item.partner_name||""} ${item.document_number||""}`.toLocaleLowerCase("pt-BR").includes(busca.toLocaleLowerCase("pt-BR")));

  return <section className="finance-workspace">
    <div className="workspace-heading">
      <div><span className="eyebrow">CONTROLE FINANCEIRO</span><h2>Contas e movimentações</h2><p>Acompanhe compromissos, recebimentos e baixas financeiras.</p></div>
      <div className="finance-actions">
        <button className="secondary-button" onClick={() => void carregar()} disabled={carregando}><RefreshCw size={15}/> Atualizar</button>
        <button className="primary-button compact" onClick={() => setFormulario(value => !value)}>Novo lançamento</button>
      </div>
    </div>

    {erro && <div className="alert-error" role="alert">{erro}</div>}
    {mensagem && <div className="finance-success" role="status">{mensagem}</div>}

    <div className="stats-grid finance-stats">
      <article><span><ArrowDownCircle size={15}/> Total em aberto a pagar</span><strong>{resumo ? moeda(resumo.a_pagar) : "—"}</strong><small>Obrigações pendentes</small></article>
      <article><span><ArrowUpCircle size={15}/> Total em aberto a receber</span><strong>{resumo ? moeda(resumo.a_receber) : "—"}</strong><small>Valores a receber</small></article>
      <article><span><Wallet size={15}/> Lançamentos em aberto</span><strong>{resumo?.em_aberto ?? "—"}</strong><small>{contas.length} contas financeiras cadastradas</small></article>
    </div>

    {formulario && <form className="data-form finance-form" onSubmit={salvar}>
      <h3>Novo lançamento financeiro</h3>
      <label>Tipo de lançamento<select name="entry_type" defaultValue="pagar"><option value="pagar">Conta a pagar</option><option value="receber">Conta a receber</option></select></label>
      <label>Descrição<input name="description" required minLength={2} maxLength={180} placeholder="Ex.: Conta de energia"/></label>
      <label>Categoria<input name="category" required minLength={2} maxLength={80} placeholder="Ex.: Despesas administrativas"/></label>
      <label>Conta financeira<select name="account_id" defaultValue=""><option value="">Sem conta vinculada</option>{contas.filter(c => c.active).map(c => <option key={c.id} value={c.id}>{c.code} — {c.name}</option>)}</select></label>
      <label>Cliente ou fornecedor<input name="partner_name" maxLength={180}/></label>
      <label>Número do documento<input name="document_number" maxLength={48}/></label>
      <label>Data de emissão<input name="issue_date" type="date" defaultValue={hoje()} required/></label>
      <label>Data de vencimento<input name="due_date" type="date" defaultValue={hoje()} required/></label>
      <label>Valor (R$)<input name="amount" type="number" min="0.01" step="0.01" required placeholder="0,00"/></label>
      <label className="wide-field">Observações<textarea name="notes" rows={2}/></label>
      <div className="form-actions"><button type="button" className="secondary-button" onClick={() => setFormulario(false)}>Cancelar</button><button className="primary-button" disabled={salvando}>{salvando ? "Salvando..." : "Salvar lançamento"}</button></div>
    </form>}

    <div className="finance-list-head">
      <div><h3>Movimentações financeiras</h3><p>Últimos lançamentos registrados na empresa.</p></div>
      <div className="finance-filter-tools"><label className="finance-status-filter"><Filter size={14}/><select aria-label="Filtrar por situação" value={situacao} onChange={e=>setSituacao(e.target.value)}><option value="todas">Todas as situações</option><option value="aberto">Em aberto</option><option value="pago">Pagos</option><option value="recebido">Recebidos</option><option value="cancelado">Cancelados</option></select></label><div className="search-box"><Search size={15}/><input aria-label="Pesquisar lançamentos" placeholder="Buscar por descrição, parceiro ou documento..." value={busca} onChange={e=>setBusca(e.target.value)}/></div><div className="workspace-tabs" aria-label="Filtrar lançamentos">
        <button className={filtro === "todos" ? "active" : ""} onClick={() => setFiltro("todos")}>Todos</button>
        <button className={filtro === "pagar" ? "active" : ""} onClick={() => setFiltro("pagar")}>A pagar</button>
        <button className={filtro === "receber" ? "active" : ""} onClick={() => setFiltro("receber")}>A receber</button>
      </div>
      </div>
    </div>

    {carregando ? <div className="empty-state">Carregando movimentações...</div> :
      <div className="data-table"><table><thead><tr><th>Descrição</th><th>Categoria</th><th>Parceiro</th><th>Vencimento</th><th>Valor</th><th>Situação</th><th>Ação</th></tr></thead>
        <tbody>{visiveis.map(item => <tr key={item.id}>
          <td><strong>{item.description}</strong><small className="cell-muted">{item.document_number || (item.entry_type === "pagar" ? "Conta a pagar" : "Conta a receber")}</small></td>
          <td>{item.category}</td><td>{item.partner_name || "—"}</td>
          <td>{new Date(`${item.due_date}T12:00:00`).toLocaleDateString("pt-BR")}</td>
          <td><strong>{moeda(item.amount)}</strong></td>
          <td><span className={item.status === "aberto" ? "status-inactive" : "status-active"}>{item.status}</span></td>
          <td>{item.status === "aberto" ? <button className="text-button" onClick={() => void baixar(item)}>{item.entry_type === "pagar" ? "Registrar pagamento" : "Registrar recebimento"}</button> : "—"}</td>
        </tr>)}</tbody></table>
        {!visiveis.length && <div className="empty-state">Nenhum lançamento encontrado para este filtro.</div>}
      </div>
    }
    <p className="workspace-note">Os lançamentos são armazenados no módulo financeiro, separados por empresa. A baixa registra a data de liquidação e impede uma segunda baixa do mesmo lançamento.</p>
  </section>;
}
