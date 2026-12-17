import {useEffect,useMemo,useState} from "react";
import {api,downloadCsv} from "../services/api";
import {Download,Filter,RefreshCw,Search} from "lucide-react";

type Summary={
 registros_por_modulo:Record<string,number>;
 documentos_por_modulo_situacao:{modulo:string;situacao:string;quantidade:number;valor:string}[];
 documentos_vencidos:number;
};

const labels:Record<string,string>={
 compras:"Compras",vendas:"Vendas",estoque:"Estoque",logistica:"Logística",
 agricultura:"Agricultura",industria:"Indústria",pessoas:"Pessoas",
 administracao:"Administração",financeiro:"Financeiro",ativos:"Ativos",operacoes:"Operações"
};

export default function Relatorios(){
 const [summary,setSummary]=useState<Summary|null>(null);
 const [loading,setLoading]=useState(true);
 const [error,setError]=useState("");
 const [exporting,setExporting]=useState("");\n const [moduleFilter,setModuleFilter]=useState("todos");\n const [statusFilter,setStatusFilter]=useState("todos");\n const [search,setSearch]=useState("");
 async function load(){
  setLoading(true);setError("");
  try{setSummary(await api<Summary>("/workflows/indicadores-resumo"))}
  catch(e){setError(e instanceof Error?e.message:"Não foi possível carregar os indicadores")}
  finally{setLoading(false)}
 }
 useEffect(()=>{void load()},[]);
 const modules=useMemo(()=>Object.entries(summary?.registros_por_modulo||{}).sort((a,b)=>b[1]-a[1]),[summary]);
 const max=Math.max(1,...modules.map(([,count])=>count));\n const documentRows=(summary?.documentos_por_modulo_situacao||[]).filter(item=>(moduleFilter==="todos"||item.modulo===moduleFilter)&&(statusFilter==="todos"||item.situacao===statusFilter)&&`${item.modulo} ${item.situacao}`.toLocaleLowerCase("pt-BR").includes(search.toLocaleLowerCase("pt-BR")));\n const totalDocumentValue=(summary?.documentos_por_modulo_situacao||[]).reduce((total,item)=>total+Number(item.valor||0),0);\n const maxDocumentCount=Math.max(1,...(summary?.documentos_por_modulo_situacao||[]).map(item=>item.quantidade));
 async function exportModule(module:string){
  setExporting(module);setError("");
  try{await downloadCsv(`/workflows/relatorio-csv/${module}`,`cs-erp-${module}.csv`)}
  catch(e){setError(e instanceof Error?e.message:"Falha ao exportar relatório")}
  finally{setExporting("")}
 }
 return <section className="reports-panel">
  <div className="reports-heading"><div><span className="eyebrow">INTELIGÊNCIA OPERACIONAL</span><h3>Relatórios e indicadores</h3><p>Visão consolidada dos registros e documentos da empresa.</p></div><button className="secondary-button" onClick={()=>void load()} disabled={loading}><RefreshCw size={15}/> Atualizar</button></div>
  {error&&<div className="alert-error">{error}</div>}
  {loading?<div className="empty-state">Consolidando indicadores...</div>:summary&&<>
   <div className="stats-grid reports-stats">
    <article><span>Registros operacionais</span><strong>{modules.reduce((total,[,count])=>total+count,0)}</strong><small>Em todos os módulos</small></article>
    <article><span>Documentos</span><strong>{summary.documentos_por_modulo_situacao.reduce((total,item)=>total+item.quantidade,0)}</strong><small>Por situação e domínio</small></article>
    <article><span>Documentos vencidos</span><strong>{summary.documentos_vencidos}</strong><small>Exigem acompanhamento</small></article>\n    <article><span>Valor documentado</span><strong>{totalDocumentValue.toLocaleString("pt-BR",{style:"currency",currency:"BRL",maximumFractionDigits:0})}</strong><small>Somatório dos documentos</small></article>
   </div>
   <div className="reports-grid">
    <article className="reports-card"><h4>Registros por módulo</h4>{modules.length?modules.map(([module,count])=><div className="report-bar-row" key={module}><div><span>{labels[module]||module}</span><strong>{count}</strong></div><div className="report-bar-track"><span style={{width:`${count/max*100}%`}}/></div></div>):<p className="empty-state">Ainda não há registros.</p>}</article>
    <article className="reports-card"><div className="reports-table-heading"><div><h4>Documentos por situação</h4><p>Filtre os dados consolidados por área e situação.</p></div><div className="reports-table-filters"><label><Filter size={13}/><select aria-label="Filtrar módulo" value={moduleFilter} onChange={e=>setModuleFilter(e.target.value)}><option value="todos">Todos os módulos</option>{Object.keys(labels).map(key=><option key={key} value={key}>{labels[key]}</option>)}</select></label><label><select aria-label="Filtrar situação" value={statusFilter} onChange={e=>setStatusFilter(e.target.value)}><option value="todos">Todas as situações</option>{Array.from(new Set(summary.documentos_por_modulo_situacao.map(item=>item.situacao))).sort().map(status=><option key={status} value={status}>{status}</option>)}</select></label><div className="search-box"><Search size={14}/><input aria-label="Pesquisar relatórios" placeholder="Pesquisar..." value={search} onChange={e=>setSearch(e.target.value)}/></div></div></div>{documentRows.length?<div className="data-table"><table><thead><tr><th>Módulo</th><th>Situação</th><th>Qtd.</th><th>Valor</th></tr></thead><tbody>{documentRows.map((item,index)=><tr key={`${item.modulo}-${item.situacao}-${index}`}><td>{labels[item.modulo]||item.modulo}</td><td>{item.situacao}</td><td>{item.quantidade}</td><td>{Number(item.valor).toLocaleString("pt-BR",{style:"currency",currency:"BRL"})}</td></tr>)}</tbody></table></div>:<p className="empty-state">Nenhum documento corresponde aos filtros selecionados.</p>}</article>
   </div>
   <article className="reports-card reports-export"><div><h4>Exportação de dados</h4><p>Baixe registros e documentos consolidados em CSV para análise externa.</p></div><div className="reports-export-list">{Object.keys(labels).map(module=><button key={module} className="secondary-button" disabled={exporting!==""} onClick={()=>void exportModule(module)}><Download size={14}/>{exporting===module?"Exportando...":labels[module]}</button>)}</div></article>
  </>}
 </section>
}
