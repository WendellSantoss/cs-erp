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
  catch(e){setError(e instanceof Error?e.message:"No foi possível carregar as notificações")}
  finally{setLoading(false)}
 },[unreadOnly]);
 useEffect(()=>{void load()},[load]);
 async function markRead(id:number){
  setBusy(id);setError("");
  try{await api(`/workspace/notifications/${id}/read`,{method:"PATCH"});setItems(current=>current.map(item=>item.id===id?{...item,read:true}:item))}
  catch(e){setError(e instanceof Error?e.message:"No foi possível atualizar a notificação")}
  finally{setBusy(null)}
 }
 async function markAll(){
  setBusy(-1);setError("");
  try{await api("/workspace/notifications/read-all",{method:"POST"});setItems(current=>unreadOnly?[]:current.map(item=>({...item,read:true})))}
  catch(e){setError(e instanceof Error?e.message:"No foi possível marcar as notificações")}
  finally{setBusy(null)}
 }
 const unread=items.filter(item=>!item.read).length;
 return <section className="notification-center">
  <div className="notification-heading"><div><span className="eyebrow">ACOMPANHAMENTO</span><h3><Bell size={18}/> Notification center</h3><p>User-targeted alerts and company-wide announcements.</p></div>
   <div className="notification-actions"><button className={unreadOnly?"secondary-button active-filter":"secondary-button"} onClick={()=>setUnreadOnly(value=>!value)}>{unreadOnly?"View all":"Unread only"}</button><button className="secondary-button" onClick={()=>void load()} disabled={loading}><RefreshCw size={14}/> Refresh</button></div>
  </div>
  {error&&<div className="alert-error">{error}</div>}
  <div className="notification-summary"><span>{items.length} displayed</span><strong>{unread} unread</strong>{unread>0&&<button onClick={()=>void markAll()} disabled={busy!==null}><CheckCheck size={14}/> Mark all as read</button>}</div>
  {loading?<div className="empty-state">Loading notificações...</div>:items.length===0?<div className="empty-state">No notifications in this view.</div>:
   <div className="notification-list">{items.map(item=><article key={item.id} className={item.read?"notification-item is-read":"notification-item"}>
    <span className={`notification-severity severity-${item.severity}`}></span>
    <div className="notification-copy"><div className="notification-title"><strong>{item.title}</strong><time>{new Date(item.created_at).toLocaleString("en-US")}</time></div><p>{item.message}</p><small>{item.user_id===null?"Company-wide announcement": "Personal notification"}</small></div>
    {!item.read&&<button className="notification-read" onClick={()=>void markRead(item.id)} disabled={busy!==null}><Check size={14}/>{busy===item.id?"Saving":"Mark as read"}</button>}
   </article>)}</div>}
 </section>;
}
