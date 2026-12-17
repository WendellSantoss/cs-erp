import {useCallback,useEffect,useState} from "react";
import {Bell,Check,CheckCheck,RefreshCw} from "lucide-react";
import {api} from "../services/api";

type NotificationItem={id:number;title:string;message:string;severity:"info"|"success"|"warning"|"error"|string;read:boolean;created_at:string;user_id:number|null};

export default function CentralNotificacoes(){
 const [items,setItems]=useState<NotificationItem[]>([]);
 const [loading,setLoading]=useState(true);
 const [busy,setBusy]=useState<number|null>(null);
 const [error,setError]=useState("");
 const [unreadOnly,setUnreadOnly]=useState(false);
 const load=useCallback(async()=>{
  setLoading(true);setError("");
  try{setItems(await api<NotificationItem[]>(`/workspace/notifications?unread_only=${unreadOnly}&limit=100`))}
  catch(e){setError(e instanceof Error?e.message:"Não foi possível carregar as notificações")}
  finally{setLoading(false)}
 },[unreadOnly]);
 useEffect(()=>{void load()},[load]);
 async function markRead(id:number){
  setBusy(id);setError("");
  try{await api(`/workspace/notifications/${id}/read`,{method:"PATCH"});setItems(current=>current.map(item=>item.id===id?{...item,read:true}:item))}
  catch(e){setError(e instanceof Error?e.message:"Não foi possível atualizar a notificação")}
  finally{setBusy(null)}
 }
 async function markAll(){
  setBusy(-1);setError("");
  try{await api("/workspace/notifications/read-all",{method:"POST"});setItems(current=>unreadOnly?[]:current.map(item=>({...item,read:true})))}
  catch(e){setError(e instanceof Error?e.message:"Não foi possível marcar as notificações")}
  finally{setBusy(null)}
 }
 const unread=items.filter(item=>!item.read).length;
 return <section className="notification-center">
  <div className="notification-heading"><div><span className="eyebrow">ACOMPANHAMENTO</span><h3><Bell size={18}/> Central de notificações</h3><p>Avisos direcionados ao usuário e comunicados gerais da empresa.</p></div>
   <div className="notification-actions"><button className={unreadOnly?"secondary-button active-filter":"secondary-button"} onClick={()=>setUnreadOnly(value=>!value)}>{unreadOnly?"Ver todas":"Somente não lidas"}</button><button className="secondary-button" onClick={()=>void load()} disabled={loading}><RefreshCw size={14}/> Atualizar</button></div>
  </div>
  {error&&<div className="alert-error">{error}</div>}
  <div className="notification-summary"><span>{items.length} exibida(s)</span><strong>{unread} não lida(s)</strong>{unread>0&&<button onClick={()=>void markAll()} disabled={busy!==null}><CheckCheck size={14}/> Marcar todas como lidas</button>}</div>
  {loading?<div className="empty-state">Carregando notificações...</div>:items.length===0?<div className="empty-state">Nenhuma notificação nesta visualização.</div>:
   <div className="notification-list">{items.map(item=><article key={item.id} className={item.read?"notification-item is-read":"notification-item"}>
    <span className={`notification-severity severity-${item.severity}`}></span>
    <div className="notification-copy"><div className="notification-title"><strong>{item.title}</strong><time>{new Date(item.created_at).toLocaleString("pt-BR")}</time></div><p>{item.message}</p><small>{item.user_id===null?"Comunicado geral": "Notificação pessoal"}</small></div>
    {!item.read&&<button className="notification-read" onClick={()=>void markRead(item.id)} disabled={busy!==null}><Check size={14}/>{busy===item.id?"Salvando":"Marcar como lida"}</button>}
   </article>)}</div>}
 </section>;
}
