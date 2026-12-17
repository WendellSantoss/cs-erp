import {useEffect,useMemo,useState} from "react";
import {api,downloadCsv} from "../services/api";
import {Download,Filter,RefreshCw,Search} from "lucide-react";

type Summary={
 records_por_modulo:Record<string,number>;
 documentos_por_modulo_situacao:{modulo:string;situacao:string;quantidade:number;valor:string}[];
 documentos_vencidos:number;
};

const labels:Record<string,string>={
 compras:"Compras",vendas:"Vendas",estoque:"Inventory",logistica:"Logística",
 agricultura:"Agriculture",industria:"Manufacturing",pessoas:"Pessoas",
 administracao:"Administração",financeiro:"Finance",ativos:"Actives",operacoes:"Operations"
};

export default function Relatorios(){
 const [summary,setSummary]=useState<Summary|null>(null);
 const [loading,setLoading]=useState(true);
 const [error,setError]=useState("");
 const [exporting,setExporting]=useState("");
 const [moduleFilter,setModuleFilter]=useState("todos");
 const [statusFilter,setStatusFilter]=useState("todos");
 const [search,setSearch]=useState("");
 async function load(){
  setLoading(true);setError("");
  try{setSummary(await api<Summary>("/workflows/indicadores-resumo"))}
  catch(e){setError(e instanceof Error?e.message:"No foi possível carregar os indicadores")}
  finally{setLoading(false)}
 }
 useEffect(()=>{void load()},[]);
 const modules=useMemo(()=>Object.entries(summary?.records_por_modulo||{}).sort((a,b)=>b[1]-a[1]),[summary]);
 const max=Math.max(1,...modules.map(([,count])=>count));
 const documentRows=(summary?.documentos_por_modulo_situacao||[]).filter(item=>(moduleFilter==="todos"||item.modulo===moduleFilter)&&(statusFilter==="todos"||item.situacao===statusFilter)&&`${item.modulo} ${item.situacao}`.toLocaleLowerCase("en-US").includes(search.toLocaleLowerCase("en-US")));
 const totalDocumentValue=(summary?.documentos_por_modulo_situacao||[]).reduce((total,item)=>total+Number(item.valor||0),0);
 async function exportModule(module:string){
  setExporting(module);setError("");
  try{await downloadCsv(`/workflows/relatorio-csv/${module}`,`cs-erp-${module}.csv`)}
  catch(e){setError(e instanceof Error?e.message:"Failed to export report")}
  finally{setExporting("")}
 }
 return <section className="reports-panel">
  <div className="reports-heading"><div><span className="eyebrow">INTELIGÊNCIA OPERACIONAL</span><h3>Reports and analytics</h3><p>Visão consolidada dos records e documentos da empresa.</p></div><button className="secondary-button" onClick={()=>void load()} disabled={loading}><RefreshCw size={15}/> Refresh</button></div>
  {error&&<div className="alert-error">{error}</div>}
  {loading?<div className="empty-state">Compiling analytics...</div>:summary&&<>
   <div className="stats-grid reports-stats">
    <article><span>Operational records</span><strong>{modules.reduce((total,[,count])=>total+count,0)}</strong><small>Across all modules</small></article>
    <article><span>Documents</span><strong>{summary.documentos_por_modulo_situacao.reduce((total,item)=>total+item.quantidade,0)}</strong><small>By status and domain</small></article>
    <article><span>Documents vencidos</span><strong>{summary.documentos_vencidos}</strong><small>Require attention</small></article>
    <article><span>Recorded value</span><strong>{totalDocumentValue.toLocaleString("en-US",{style:"currency",currency:"BRL",maximumFractionDigits:0})}</strong><small>Total document value</small></article>
   </div>
   <div className="reports-grid">
    <article className="reports-card"><h4>Records by module</h4>{modules.length?modules.map(([module,count])=><div className="report-bar-row" key={module}><div><span>{labels[module]||module}</span><strong>{count}</strong></div><div className="report-bar-track"><span style={{width:`${count/max*100}%`}}/></div></div>):<p className="empty-state">Ainda não há records.</p>}</article>
    <article className="reports-card"><div className="reports-table-heading"><div><h4>Documents por situação</h4><p>Filter consolidated data by area and status.</p></div><div className="reports-table-filters"><label><Filter size={13}/><select aria-label="Filter module" value={moduleFilter} onChange={e=>setModuleFilter(e.target.value)}><option value="todos">All modules</option>{Object.keys(labels).map(key=><option key={key} value={key}>{labels[key]}</option>)}</select></label><label><select aria-label="Filter status" value={statusFilter} onChange={e=>setStatusFilter(e.target.value)}><option value="todos">All statuses</option>{Array.from(new Set(summary.documentos_por_modulo_situacao.map(item=>item.situacao))).sort().map(status=><option key={status} value={status}>{status}</option>)}</select></label><div className="search-box"><Search size={14}/><input aria-label="Search reports" placeholder="Search..." value={search} onChange={e=>setSearch(e.target.value)}/></div></div></div>{documentRows.length?<div className="data-table"><table><thead><tr><th>Module</th><th>Status</th><th>Qty.</th><th>Amount</th></tr></thead><tbody>{documentRows.map((item,index)=><tr key={`${item.modulo}-${item.situacao}-${index}`}><td>{labels[item.modulo]||item.modulo}</td><td>{item.situacao}</td><td>{item.quantidade}</td><td>{Number(item.valor).toLocaleString("en-US",{style:"currency",currency:"BRL"})}</td></tr>)}</tbody></table></div>:<p className="empty-state">No documents match the selected filters.</p>}</article>
   </div>
   <article className="reports-card reports-export"><div><h4>Data export</h4><p>Baixe records e documentos consolidados em CSV para análise externa.</p></div><div className="reports-export-list">{Object.keys(labels).map(module=><button key={module} className="secondary-button" disabled={exporting!==""} onClick={()=>void exportModule(module)}><Download size={14}/>{exporting===module?"Exporting...":labels[module]}</button>)}</div></article>
  </>}
 </section>
}
