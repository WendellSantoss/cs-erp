import { useCallback, useEffect, useState, type FormEvent } from "react";
import { ArrowDownToLine, ArrowUpFromLine, Boxes, Plus, RefreshCw, Search, Users } from "lucide-react";
import { api } from "../services/api";

type Contato = { id:number; code:string; name:string; document:string|null; email:string|null; phone:string|null; city:string|null; state:string|null; active:boolean };
type Produto = { id:number; sku:string; name:string; unit:string; sale_price:string; cost_price:string; active:boolean };
type Deposito = { id:number; code:string; name:string; location:string|null; active:boolean };
type Saldo = { product_id:number; sku:string; product_name:string; warehouse_id:number; warehouse_name:string; quantity:string };
type Movimento = { id:number; product_id:number; warehouse_id:number; kind:string; quantity:string; reference:string|null; notes:string|null; created_at:string };
type Aba = "produtos"|"clientes"|"fornecedores"|"depositos"|"saldos"|"movimentos";

const abas:{id:Aba;label:string}[]=[
 {id:"produtos",label:"Produtos"},{id:"clientes",label:"Clientes"},{id:"fornecedores",label:"Fornecedores"},
 {id:"depositos",label:"Depósitos"},{id:"saldos",label:"Saldos"},{id:"movimentos",label:"Movimentações"}
];

export default function EstoqueCadastros(){
 const [aba,setAba]=useState<Aba>("produtos");
 const [clientes,setClientes]=useState<Contato[]>([]),[fornecedores,setFornecedores]=useState<Contato[]>([]);
 const [produtos,setProdutos]=useState<Produto[]>([]),[depositos,setDepositos]=useState<Deposito[]>([]);
 const [saldos,setSaldos]=useState<Saldo[]>([]),[movimentos,setMovimentos]=useState<Movimento[]>([]);
 const [form,setForm]=useState(false),[loading,setLoading]=useState(true),[saving,setSaving]=useState(false);
 const [error,setError]=useState(""),[notice,setNotice]=useState(""),[query,setQuery]=useState("");
 const corresponde=(...valores:Array<string|null|undefined>)=>{const termo=query.trim().toLocaleLowerCase("pt-BR");return !termo||valores.some(valor=>String(valor??"").toLocaleLowerCase("pt-BR").includes(termo));};

 const carregar=useCallback(async()=>{
  setLoading(true);setError("");
  try{
   const [c,f,p,d,s,m]=await Promise.all([
    api<Contato[]>("/customers"),api<Contato[]>("/suppliers"),api<Produto[]>("/products"),
    api<Deposito[]>("/warehouses"),api<Saldo[]>("/inventory/stock"),api<Movimento[]>("/inventory/movements")
   ]);
   setClientes(c);setFornecedores(f);setProdutos(p);setDepositos(d);setSaldos(s);setMovimentos(m);
  }catch(e){setError(e instanceof Error?e.message:"Não foi possível carregar os cadastros e o estoque.")}
  finally{setLoading(false)}
 },[]);
 useEffect(()=>{void carregar()},[carregar]);

 async function salvar(event:FormEvent<HTMLFormElement>){
  event.preventDefault();setSaving(true);setError("");setNotice("");
  const f=new FormData(event.currentTarget);
  const value=(key:string)=>String(f.get(key)||"");
  let path="",payload:Record<string,unknown>={};
  if(aba==="produtos"){
   path="/products";payload={sku:value("code"),name:value("name"),description:value("description")||null,unit:value("unit")||"UN",sale_price:value("sale_price")||"0",cost_price:value("cost_price")||"0"};
  }else if(aba==="clientes"||aba==="fornecedores"){
   path=aba==="clientes"?"/customers":"/suppliers";
   payload={code:value("code"),name:value("name"),document:value("document")||null,email:value("email")||null,phone:value("phone")||null,city:value("city")||null,state:value("state").toUpperCase()||null};
  }else if(aba==="depositos"){
   path="/warehouses";payload={code:value("code"),name:value("name"),location:value("location")||null};
  }else{
   path="/inventory/movements";payload={product_id:Number(value("product_id")),warehouse_id:Number(value("warehouse_id")),kind:value("kind"),quantity:value("quantity"),reference:value("reference")||null,notes:value("notes")||null};
  }
  try{
   await api(path,{method:"POST",body:JSON.stringify(payload)});
   setForm(false);setNotice(aba==="movimentos"?"Movimentação de estoque registrada.":"Cadastro realizado com sucesso.");
   await carregar();
  }catch(e){setError(e instanceof Error?e.message:"Não foi possível salvar os dados.")}
  finally{setSaving(false)}
 }

 function tabela(){
  if(aba==="produtos")return <table><thead><tr><th>Produto</th><th>SKU</th><th>Unidade</th><th>Custo</th><th>Venda</th><th>Situação</th></tr></thead><tbody>{produtos.filter(p=>corresponde(p.name,p.sku,p.unit)).map(p=><tr key={p.id}><td><strong>{p.name}</strong></td><td>{p.sku}</td><td>{p.unit}</td><td>{Number(p.cost_price).toLocaleString("pt-BR",{style:"currency",currency:"BRL"})}</td><td>{Number(p.sale_price).toLocaleString("pt-BR",{style:"currency",currency:"BRL"})}</td><td>{p.active?"Ativo":"Inativo"}</td></tr>)}</tbody></table>;
  if(aba==="clientes"||aba==="fornecedores"){const rows=aba==="clientes"?clientes:fornecedores;return <table><thead><tr><th>Nome</th><th>Código</th><th>Documento</th><th>E-mail</th><th>Telefone</th><th>Localização</th></tr></thead><tbody>{rows.filter(x=>corresponde(x.name,x.code,x.document,x.email,x.phone,x.city,x.state)).map(x=><tr key={x.id}><td><strong>{x.name}</strong></td><td>{x.code}</td><td>{x.document||"—"}</td><td>{x.email||"—"}</td><td>{x.phone||"—"}</td><td>{[x.city,x.state].filter(Boolean).join(" / ")||"—"}</td></tr>)}</tbody></table>}
  if(aba==="depositos")return <table><thead><tr><th>Depósito</th><th>Código</th><th>Localização</th><th>Situação</th></tr></thead><tbody>{depositos.filter(x=>corresponde(x.name,x.code,x.location)).map(x=><tr key={x.id}><td><strong>{x.name}</strong></td><td>{x.code}</td><td>{x.location||"—"}</td><td>{x.active?"Ativo":"Inativo"}</td></tr>)}</tbody></table>;
  if(aba==="saldos")return <table><thead><tr><th>Produto</th><th>SKU</th><th>Depósito</th><th>Quantidade</th></tr></thead><tbody>{saldos.filter(x=>corresponde(x.product_name,x.sku,x.warehouse_name)).map((x,i)=><tr key={i}><td><strong>{x.product_name}</strong></td><td>{x.sku}</td><td>{x.warehouse_name}</td><td>{Number(x.quantity).toLocaleString("pt-BR")}</td></tr>)}</tbody></table>;
  return <table><thead><tr><th>Data</th><th>Produto</th><th>Depósito</th><th>Tipo</th><th>Quantidade</th><th>Referência</th></tr></thead><tbody>{movimentos.filter(x=>corresponde(x.kind,x.reference,x.notes,produtos.find(p=>p.id===x.product_id)?.name,depositos.find(d=>d.id===x.warehouse_id)?.name)).map(x=><tr key={x.id}><td>{new Date(x.created_at).toLocaleDateString("pt-BR")}</td><td>{produtos.find(p=>p.id===x.product_id)?.name||`#${x.product_id}`}</td><td>{depositos.find(d=>d.id===x.warehouse_id)?.name||`#${x.warehouse_id}`}</td><td>{x.kind}</td><td>{Number(x.quantity).toLocaleString("pt-BR")}</td><td>{x.reference||"—"}</td></tr>)}</tbody></table>;
 }

 return <section className="stock-workspace">
  <div className="workspace-heading"><div><span className="eyebrow">CADASTROS E CONTROLE DE ESTOQUE</span><h2>Produtos e inventário</h2><p>Gerencie itens, parceiros, depósitos e movimentações de estoque.</p></div><div className="finance-actions"><button className="secondary-button" onClick={()=>void carregar()} disabled={loading}><RefreshCw size={15}/> Atualizar</button><button className="primary-button compact" onClick={()=>setForm(v=>!v)}><Plus size={15}/> Novo {aba==="movimentos"||aba==="saldos"?"movimento":"cadastro"}</button></div></div>
  <div className="stock-tabs">{abas.map(x=><button key={x.id} className={aba===x.id?"active":""} onClick={()=>{setAba(x.id);setForm(false);setError("");setNotice("")}}>{x.label}</button>)}</div>
  {error&&<div className="alert-error" role="alert">{error}</div>}{notice&&<div className="finance-success" role="status">{notice}</div>}
  <div className="stats-grid stock-stats"><article><span><Boxes size={15}/> Produtos ativos</span><strong>{produtos.filter(x=>x.active).length}</strong><small>Itens cadastrados</small></article><article><span><ArrowDownToLine size={15}/> Depósitos ativos</span><strong>{depositos.filter(x=>x.active).length}</strong><small>Locais de armazenamento</small></article><article><span><ArrowUpFromLine size={15}/> Movimentações</span><strong>{movimentos.length}</strong><small>Últimos registros consultados</small></article><article><span><Users size={15}/> Parceiros</span><strong>{clientes.length+fornecedores.length}</strong><small>Clientes e fornecedores</small></article></div>
  {form&&<form className="data-form stock-form" onSubmit={salvar}>
   <h3>{aba==="movimentos"?"Registrar movimentação":aba==="produtos"?"Cadastrar produto":aba==="depositos"?"Cadastrar depósito":aba==="clientes"?"Cadastrar cliente":"Cadastrar fornecedor"}</h3>
   {aba==="produtos"?<><label>SKU<input name="code" required pattern="[A-Za-z0-9_.-]+" /></label><label>Nome do produto<input name="name" required minLength={2}/></label><label>Unidade<input name="unit" defaultValue="UN" required/></label><label>Preço de custo<input name="cost_price" type="number" min="0" step="0.01" defaultValue="0"/></label><label>Preço de venda<input name="sale_price" type="number" min="0" step="0.01" defaultValue="0"/></label><label className="wide-field">Descrição<input name="description"/></label></>:
   aba==="clientes"||aba==="fornecedores"?<><label>Código<input name="code" required pattern="[A-Za-z0-9_-]+"/></label><label>Nome<input name="name" required minLength={2}/></label><label>CPF/CNPJ<input name="document"/></label><label>E-mail<input name="email" type="email"/></label><label>Telefone<input name="phone"/></label><label>Cidade<input name="city"/></label><label>UF<input name="state" minLength={2} maxLength={2}/></label></>:
   aba==="depositos"?<><label>Código<input name="code" required pattern="[A-Za-z0-9_-]+"/></label><label>Nome do depósito<input name="name" required minLength={2}/></label><label className="wide-field">Localização<input name="location"/></label></>:
   <><label>Produto<select name="product_id" required defaultValue=""><option value="" disabled>Selecione um produto</option>{produtos.filter(x=>x.active).map(x=><option key={x.id} value={x.id}>{x.sku} — {x.name}</option>)}</select></label><label>Depósito<select name="warehouse_id" required defaultValue=""><option value="" disabled>Selecione um depósito</option>{depositos.filter(x=>x.active).map(x=><option key={x.id} value={x.id}>{x.code} — {x.name}</option>)}</select></label><label>Tipo<select name="kind" defaultValue="entrada"><option value="entrada">Entrada</option><option value="saida">Saída</option><option value="ajuste">Ajuste</option></select></label><label>Quantidade<input name="quantity" type="number" min="0.001" step="0.001" required/></label><label>Documento de referência<input name="reference"/></label><label className="wide-field">Observações<input name="notes"/></label></>}
   <div className="form-actions"><button type="button" className="secondary-button" onClick={()=>setForm(false)}>Cancelar</button><button className="primary-button" disabled={saving}>{saving?"Salvando...":"Salvar"}</button></div>
  </form>}
  <div className="finance-list-head"><div><h3>{abas.find(x=>x.id===aba)?.label}</h3><p>Informações atualizadas diretamente pela API do CS-ERP.</p></div><div className="stock-list-tools"><div className="search-box"><Search size={15}/><input aria-label="Pesquisar nesta seção" placeholder="Pesquisar nesta seção..." value={query} onChange={e=>setQuery(e.target.value)}/></div><span className="stock-count">{aba==="produtos"?produtos.length:aba==="clientes"?clientes.length:aba==="fornecedores"?fornecedores.length:aba==="depositos"?depositos.length:aba==="saldos"?saldos.length:movimentos.length} registros</span></div></div>
  {loading?<div className="empty-state">Carregando cadastros...</div>:<div className="data-table">{tabela()}{(aba==="produtos"?produtos:aba==="clientes"?clientes:aba==="fornecedores"?fornecedores:aba==="depositos"?depositos:aba==="saldos"?saldos:movimentos).length===0&&<div className="empty-state">Nenhum registro cadastrado nesta seção.</div>}</div>}
  <p className="workspace-note">Cadastros e movimentações respeitam o isolamento por empresa. Saídas sem saldo suficiente são recusadas pela API.</p>
 </section>;
}
