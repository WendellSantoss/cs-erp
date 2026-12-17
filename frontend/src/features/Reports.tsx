import { useEffect, useMemo, useState } from "react";
import { Download, Filter, RefreshCw, Search } from "lucide-react";
import { api, downloadCsv } from "../services/api";

type ReportSummary = {
  registros_por_modulo: Record<string, number>;
  documentos_por_modulo_situacao: { modulo: string; situacao: string; quantidade: number; valor: string }[];
  documentos_vencidos: number;
};

const moduleLabels: Record<string, string> = {
  compras: "Purchasing", vendas: "Sales", estoque: "Inventory", logistica: "Logistics",
  agricultura: "Agriculture", industria: "Manufacturing", pessoas: "People",
  administracao: "Administration", financeiro: "Finance", ativos: "Assets", operacoes: "Operations"
};

const statusLabels: Record<string, string> = { aberto: "Open", pendente: "Pending", aprovado: "Approved", concluido: "Completed", cancelado: "Cancelled", rascunho: "Draft", pago: "Paid", recebido: "Received" };

const formatCurrency = (value: string | number) =>
  Number(value).toLocaleString("en-US", { style: "currency", currency: "BRL" });

export default function ReportsPanel() {
  const [summary, setSummary] = useState<ReportSummary | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState("");
  const [exporting, setExporting] = useState("");
  const [moduleFilter, setModuleFilter] = useState("all");
  const [statusFilter, setStatusFilter] = useState("all");
  const [search, setSearch] = useState("");

  async function load() {
    setLoading(true);
    setError("");
    try {
      setSummary(await api<ReportSummary>("/workflows/indicadores-resumo"));
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Unable to load analytics.");
    } finally {
      setLoading(false);
    }
  }

  useEffect(() => { void load(); }, []);

  const modules = useMemo(
    () => Object.entries(summary?.registros_por_modulo || {}).sort((a, b) => b[1] - a[1]),
    [summary]
  );
  const maxCount = Math.max(1, ...modules.map(([, count]) => count));
  const documentRows = (summary?.documentos_por_modulo_situacao || []).filter(item =>
    (moduleFilter === "all" || item.modulo === moduleFilter) &&
    (statusFilter === "all" || item.situacao === statusFilter) &&
    `${moduleLabels[item.modulo] || item.modulo} ${statusLabels[item.situacao] || item.situacao}`.toLocaleLowerCase("en-US").includes(search.toLocaleLowerCase("en-US"))
  );
  const totalDocumentValue = (summary?.documentos_por_modulo_situacao || [])
    .reduce((total, item) => total + Number(item.valor || 0), 0);

  async function exportModule(module: string) {
    setExporting(module);
    setError("");
    try {
      await downloadCsv(`/workflows/relatorio-csv/${module}`, `cs-erp-${module}.csv`);
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Failed to export the report.");
    } finally {
      setExporting("");
    }
  }

  return (
    <section className="reports-panel">
      <div className="reports-heading">
        <div><span className="eyebrow">OPERATIONAL INTELLIGENCE</span><h3>Reports and analytics</h3><p>Consolidated view of company records and documents.</p></div>
        <button className="secondary-button" onClick={() => void load()} disabled={loading}><RefreshCw size={15} /> Refresh</button>
      </div>
      {error && <div className="alert-error">{error}</div>}
      {loading ? <div className="empty-state">Compiling analytics...</div> : summary && <>
        <div className="stats-grid reports-stats">
          <article><span>Operational records</span><strong>{modules.reduce((total, [, count]) => total + count, 0)}</strong><small>Across all modules</small></article>
          <article><span>Documents</span><strong>{summary.documentos_por_modulo_situacao.reduce((total, item) => total + item.quantidade, 0)}</strong><small>By status and domain</small></article>
          <article><span>Overdue documents</span><strong>{summary.documentos_vencidos}</strong><small>Require attention</small></article>
          <article><span>Recorded value</span><strong>{formatCurrency(totalDocumentValue)}</strong><small>Total document value</small></article>
        </div>

        <div className="reports-grid">
          <article className="reports-card">
            <h4>Records by module</h4>
            {modules.length ? modules.map(([module, count]) => <div className="report-bar-row" key={module}>
              <div><span>{moduleLabels[module] || module}</span><strong>{count}</strong></div>
              <div className="report-bar-track"><span style={{ width: `${count / maxCount * 100}%` }} /></div>
            </div>) : <p className="empty-state">No records yet.</p>}
          </article>

          <article className="reports-card">
            <div className="reports-table-heading">
              <div><h4>Documents by status</h4><p>Filter consolidated data by area and status.</p></div>
              <div className="reports-table-filters">
                <label><Filter size={13} /><select aria-label="Filter module" value={moduleFilter} onChange={event => setModuleFilter(event.target.value)}>
                  <option value="all">All modules</option>{Object.keys(moduleLabels).map(key => <option key={key} value={key}>{moduleLabels[key]}</option>)}
                </select></label>
                <label><select aria-label="Filter status" value={statusFilter} onChange={event => setStatusFilter(event.target.value)}>
                  <option value="all">All statuses</option>{Array.from(new Set(summary.documentos_por_modulo_situacao.map(item => item.situacao))).sort().map(status => <option key={status} value={status}>{status}</option>)}
                </select></label>
                <div className="search-box"><Search size={14} /><input aria-label="Search reports" placeholder="Search..." value={search} onChange={event => setSearch(event.target.value)} /></div>
              </div>
            </div>
            {documentRows.length ? <div className="data-table"><table><thead><tr><th>Module</th><th>Status</th><th>Qty.</th><th>Amount</th></tr></thead><tbody>
              {documentRows.map((item, index) => <tr key={`${item.modulo}-${item.situacao}-${index}`}><td>{moduleLabels[item.modulo] || item.modulo}</td><td>{statusLabels[item.situacao] || item.situacao}</td><td>{item.quantidade}</td><td>{formatCurrency(item.valor)}</td></tr>)}
            </tbody></table></div> : <p className="empty-state">No documents match the selected filters.</p>}
          </article>
        </div>

        <article className="reports-card reports-export">
          <div><h4>Data export</h4><p>Download consolidated records and documents as CSV for external analysis.</p></div>
          <div className="reports-export-list">{Object.keys(moduleLabels).map(module => <button key={module} className="secondary-button" disabled={exporting !== ""} onClick={() => void exportModule(module)}>
            <Download size={14} />{exporting === module ? "Exporting..." : moduleLabels[module]}
          </button>)}</div>
        </article>
      </>}
    </section>
  );
}
