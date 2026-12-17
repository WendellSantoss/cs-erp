import {useEffect,useMemo,useState,type FormEvent} from "react";
import {api} from "../services/api";
import {Plus,RefreshCw,Search} from "lucide-react";
import Financeiro from "./Financeiro";
import EstoqueCadastros from "./EstoqueCadastros";
import CentralNotificacoes from "./CentralNotificacoes";
import Relatorios from "./Relatorios";
type M="cadastros"|"compras"|"vendas"|"financeiro"|"agricultura"|"industria"|"pessoas"|"ativos"|"operacoes"|"logistica"|"relatorios"|"administracao";
type R={id:number;entity:string;code:string;name:string;description:string|null;status:string;created_at:string};
type D={id:number;kind:string;number:string;title:string;partner_name:string|null;status:string;issue_date:string|null;due_date:string|null;total:string};
type Dashboard={cadastros_por_modulo:Record<string,number>;documentos:{modulo:string;status:string;quantidade:number;valor_total:string}[];notificacoes_nao_lidas:number};
const modules:{id:M;label:string;desc:string;entities:string[];kinds:string[]}[]=[
{id:"cadastros",label:"Registros e estoque",desc:"Clientes, fornecedores, produtos, depósitos e inventário.",entities:["clientes","fornecedores","produtos","depositos","categorias","unidades"],kinds:["movimento_estoque","inventario","transferencia"]},
{id:"compras",label:"Compras e suprimentos",desc:"Cotações, pedidos de compra, recebimentos e devoluções.",entities:["requisicoes","fornecedores","condicoes_pagamento"],kinds:["cotacao","pedido_compra","recebimento","devolucao_compra"]},
{id:"vendas",label:"Vendas e faturamento",desc:"Orçamentos, pedidos, faturamento e devoluções.",entities:["clientes","tabelas_preco","vendedores","canais_venda"],kinds:["orcamento","pedido_venda","faturamento","devolucao_venda"]},
{id:"financeiro",label:"Financeiro",desc:"Contas a pagar e receber, bancos e fluxo de caixa.",entities:["contas_bancarias","centros_custo","categorias_financeiras","formas_pagamento"],kinds:["conta_pagar","conta_receber","transferencia_bancaria","conciliacao"]},
{id:"agricultura",label:"Agricultura",desc:"Propriedades, safras, talhões, culturas e insumos.",entities:["propriedades","safras","talhoes","culturas","insumos","maquinas"],kinds:["planejamento_safra","aplicacao_insumo","atividade_campo","colheita"]},
{id:"logistica",label:"Logística",desc:"Rotas, entregas, frota e acompanhamento operacional.",entities:["rotas","entregas","veiculos","acompanhamentos"],kinds:["ordem_entrega","ocorrencia_entrega","comprovante_entrega"]},
{id:"industria",label:"Indústria",desc:"Matérias-primas, estruturas e ordens de fabricação.",entities:["produtos_acabados","materias_primas","estruturas_produto","centros_trabalho","roteiros"],kinds:["ordem_fabricacao","apontamento_producao","consumo_material","controle_qualidade"]},
{id:"pessoas",label:"Pessoas e equipes",desc:"Funcionários, cargos, equipes e departamentos.",entities:["funcionarios","cargos","equipes","departamentos","habilidades"],kinds:["admissao","movimentacao_funcional","avaliacao","treinamento"]},
{id:"ativos",label:"Ativos e manutenção",desc:"Patrimônio, equipamentos, veículos e manutenção.",entities:["ativos","equipamentos","veiculos","planos_manutencao","locais"],kinds:["ordem_manutencao","inspecao","movimentacao_ativo","baixa_patrimonial"]},
{id:"operacoes",label:"Operações",desc:"Ordens de serviço, tarefas, equipes e ocorrências.",entities:["ordens_servico","tarefas","equipes","locais","contratos"],kinds:["ordem_servico","apontamento","checklist","ocorrencia"]},
{id:"relatorios",label:"Relatórios",desc:"Indicadores gerenciais, gráficos e exportações.",entities:["indicadores"],kinds:["relatorios"]},{id:"administracao",label:"Governança",desc:"Políticas, integrações, perfis e parâmetros.",entities:["politicas","integracoes","perfis_acesso","parametros"],kinds:["solicitacao_acesso","execucao_integracao","evento_conformidade"]}];
export default function ERPWorkspace(){
 const [module,setModule]=useState<M>("cadastros"),[records,setRecords]=useState<R[]>([]),[docs,setDocs]=useState<D[]>([]),[page,setPage]=useState(1);
 const [view,setView]=useState<"records"|"documents">("records"),[entity,setEntity]=useState("clientes"),[kind,setKind]=useState("movimento_estoque"),[loading,setLoading]=useState(false),[error,setError]=useState(""),[query,setQuery]=useState(""),[form,setForm]=useState(false),[dashboard,setDashboard]=useState<Dashboard|null>(null);
 const current=modules.find(x=>x.id===module)!;
 useEffect(()=>{setEntity(current.entities[0]);setKind(current.kinds[0]);setView("records");setForm(false);setPage(1)},[module]);
 async function load(){setLoading(true);setError("");try{const [r,d]=await Promise.all([api<R[]>(`/workspace/records?module=${module}&limit=500`),api<D[]>(`/workspace/documents?module=${module}&limit=500`)]);setRecords(r);setDocs(d)}catch(e){setError(e instanceof Error?e.message:"Não foi possível consultar esta área")}finally{setLoading(false)}}
 useEffect(()=>{if(module==="relatorios")return;void load()},[module]);
 useEffect(()=>{let active=true;api<Dashboard>("/workspace/dashboard").then(result=>{if(active)setDashboard(result)}).catch(e=>{if(active)setError(e instanceof Error?e.message:"Não foi possível carregar os indicadores")});return()=>{active=false}},[]);
 async function save(e:FormEvent<HTMLFormElement>){
  e.preventDefault();
  const f=new FormData(e.currentTarget);
  let data:Record<string,unknown>;
  try{data=JSON.parse(String(f.get("data")||"{}"))}catch{setError("As informações complementares devem estar em formato JSON válido.");return}
  const documentOperations:Record<string,string>={cotacao:"cotacoes",pedido_compra:"pedidos",recebimento:"recebimentos",devolucao_compra:"devolucoes",orcamento:"orcamentos",pedido_venda:"pedidos",faturamento:"faturamentos",devolucao_venda:"devolucoes",ordem_fabricacao:"ordens_producao",ordem_manutencao:"ordens_manutencao",inspecao:"inspecao",movimentacao_ativo:"movimentacao_ativo",baixa_patrimonial:"baixa_patrimonial"};
  const operation=view==="records"?entity:(documentOperations[kind]||kind);
  const payload=view==="records"?{
   codigo:f.get("code"),titulo:f.get("name"),descricao:f.get("description")||null,dados:data
  }:{
   codigo:f.get("number"),titulo:f.get("title"),parceiro:f.get("partner_name")||null,
   data_emissao:f.get("issue_date")||null,data_vencimento:f.get("due_date")||null,
   valor:f.get("total")||"0",dados:data
  };
  try{
   await api(`/workflows/${module}/${operation}`,{method:"POST",body:JSON.stringify(payload)});
   setForm(false);await load();
  }catch(e){setError(e instanceof Error?e.message:"Não foi possível salvar as informações")}
 }
 const rs=useMemo(()=>records.filter(x=>(x.name+x.code+x.entity).toLowerCase().includes(query.toLowerCase())),[records,query]);
 const ds=useMemo(()=>docs.filter(x=>(x.title+x.number+(x.partner_name||"")).toLowerCase().includes(query.toLowerCase())),[docs,query]);
 const pageSize=20;
 const visibleRecords=rs.slice((page-1)*pageSize,page*pageSize);
 const visibleDocs=ds.slice((page-1)*pageSize,page*pageSize);
 const pageCount=Math.max(1,Math.ceil((view==="records"?rs.length:ds.length)/pageSize));
 return <section className="erp-workspace"><div className="workspace-heading"><div><span className="eyebrow">CENTRAL DE OPERAÇÕES</span><h2>Gestão integrada</h2><p>Registros e documentos organizados por área da empresa.</p></div><button className="secondary-button" onClick={()=>void load()}><RefreshCw size={15}/> Atualizar informações</button></div>
 <div className="stats-grid workspace-stats"><article><span>Registros cadastrados</span><strong>{dashboard?Object.values(dashboard.cadastros_por_modulo).reduce((total,value)=>total+value,0):"—"}</strong><small>Em todos os módulos</small></article><article><span>Documentos registrados</span><strong>{dashboard?dashboard.documentos.reduce((total,item)=>total+item.quantidade,0):"—"}</strong><small>Todos os status</small></article><article><span>Notificações pendentes</span><strong>{dashboard?dashboard.notificacoes_nao_lidas:"—"}</strong><small>Aguardando leitura</small></article></div>\n <CentralNotificacoes/>\n <div className="workspace-modules">{modules.map(m=><button key={m.id} className={module===m.id?"workspace-module selected":"workspace-module"} onClick={()=>setModule(m.id)}><strong>{m.label}</strong><small>{m.desc}</small></button>)}</div>
 {module==="cadastros"?<EstoqueCadastros/>:module==="financeiro"?<Financeiro/>:module==="relatorios"?<Relatorios/>:<div className="workspace-panel"><div className="workspace-panel-head"><div><h3>{current.label}</h3><p>{current.desc}</p></div><button className="primary-button compact" onClick={()=>setForm(!form)}><Plus size={15}/> Novo lançamento</button></div>
 <div className="workspace-toolbar"><div className="workspace-tabs"><button className={view==="records"?"active":""} onClick={()=>{setView("records");setForm(false);setPage(1)}}>Registros ({records.length})</button><button className={view==="documents"?"active":""} onClick={()=>{setView("documents");setForm(false);setPage(1)}}>Documentos ({docs.length})</button></div><div className="search-box"><Search size={16}/><input placeholder="Pesquisar informações..." value={query} onChange={e=>{setQuery(e.target.value);setPage(1)}}/></div></div>
 {error&&<div className="alert-error">{error}</div>}{form&&<form className="data-form workspace-form" onSubmit={save}><h3>{view==="records"?"Novo registro":"Novo documento"}</h3>{view==="records"?<><label>Categoria<select value={entity} onChange={e=>setEntity(e.target.value)}>{current.entities.map(x=><option key={x} value={x}>{x.replaceAll("_"," ")}</option>)}</select></label><label>Código<input name="code" required/></label><label>Nome<input name="name" required minLength={2}/></label><label>Descrição<input name="description"/></label></>:<><label>Categoria<select value={kind} onChange={e=>setKind(e.target.value)}>{current.kinds.map(x=><option key={x} value={x}>{x.replaceAll("_"," ")}</option>)}</select></label><label>Número<input name="number" required/></label><label>Título<input name="title" required/></label><label>Cliente, fornecedor ou responsável<input name="partner_name"/></label><label>Data de emissão<input name="issue_date" type="date"/></label><label>Data de vencimento<input name="due_date" type="date"/></label><label>Valor (R$)<input name="total" type="number" min="0" step="0.01" defaultValue="0"/></label></>}<label className="wide-field">Informações complementares (formato JSON)<textarea name="data" rows={3} defaultValue="{}"/></label><div className="form-actions"><button type="button" className="secondary-button" onClick={()=>setForm(false)}>Cancelar</button><button className="primary-button">Salvar informações</button></div></form>}
 {loading?<div className="empty-state">Carregando informações...</div>:view==="records"?<div className="data-table"><table><thead><tr><th>Registro</th><th>Categoria</th><th>Código</th><th>Situação</th><th>Data de criação</th></tr></thead><tbody>{visibleRecords.map(x=><tr key={x.id}><td><strong>{x.name}</strong><small className="cell-muted">{x.description||"—"}</small></td><td>{x.entity}</td><td>{x.code}</td><td><span className="status-active">{x.status}</span></td><td>{new Date(x.created_at).toLocaleDateString("pt-BR")}</td></tr>)}</tbody></table>{!rs.length&&<div className="empty-state">Nenhum registro encontrado.</div>}</div>:<div className="data-table"><table><thead><tr><th>Documento</th><th>Categoria</th><th>Cliente, fornecedor ou responsável</th><th>Data de emissão</th><th>Data de vencimento</th><th>Valor (R$)</th><th>Situação</th></tr></thead><tbody>{visibleDocs.map(x=><tr key={x.id}><td><strong>{x.title}</strong><small className="cell-muted">{x.number}</small></td><td>{x.kind}</td><td>{x.partner_name||"—"}</td><td>{x.issue_date||"—"}</td><td>{x.due_date||"—"}</td><td>{Number(x.total).toLocaleString("pt-BR",{style:"currency",currency:"BRL"})}</td><td><span className="status-active">{x.status}</span></td></tr>)}</tbody></table>{!ds.length&&<div className="empty-state">Nenhum documento encontrado.</div>}</div>}
 <div className="workspace-pagination"><span>Mostrando {view==="records"?visibleRecords.length:visibleDocs.length} de {view==="records"?rs.length:ds.length} resultado(s)</span><div><button className="secondary-button" disabled={page<=1} onClick={()=>setPage(value=>Math.max(1,value-1))}>Anterior</button><strong>Página {page} de {pageCount}</strong><button className="secondary-button" disabled={page>=pageCount} onClick={()=>setPage(value=>Math.min(pageCount,value+1))}>Próxima</button></div></div>\n <p className="workspace-note">Dados isolados por empresa. Criações e alterações de situação registram auditoria. Campos especializados podem ser estruturados em dados adicionais.</p></div>}</section>;
}
