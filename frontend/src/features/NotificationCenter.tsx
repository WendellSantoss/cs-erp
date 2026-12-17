import { useCallback, useEffect, useState } from "react";
import { Bell, Check, CheckCheck, RefreshCw } from "lucide-react";
import { api } from "../services/api";

type NotificationItem = {
  id: number;
  title: string;
  message: string;
  severity: "info" | "success" | "warning" | "error" | string;
  read: boolean;
  created_at: string;
  user_id: number | null;
};

export default function NotificationCenter() {
  const [items, setItems] = useState<NotificationItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [busyId, setBusyId] = useState<number | null>(null);
  const [error, setError] = useState("");
  const [unreadOnly, setUnreadOnly] = useState(false);

  const load = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      setItems(await api<NotificationItem[]>(`/workspace/notifications?unread_only=${unreadOnly}&limit=100`));
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Unable to load notifications.");
    } finally {
      setLoading(false);
    }
  }, [unreadOnly]);

  useEffect(() => { void load(); }, [load]);

  async function markRead(id: number) {
    setBusyId(id);
    setError("");
    try {
      await api(`/workspace/notifications/${id}/read`, { method: "PATCH" });
      setItems(current => current.map(item => item.id === id ? { ...item, read: true } : item));
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Unable to update the notification.");
    } finally {
      setBusyId(null);
    }
  }

  async function markAllRead() {
    setBusyId(-1);
    setError("");
    try {
      await api("/workspace/notifications/read-all", { method: "POST" });
      setItems(current => unreadOnly ? [] : current.map(item => ({ ...item, read: true })));
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Unable to mark notifications as read.");
    } finally {
      setBusyId(null);
    }
  }

  const unreadCount = items.filter(item => !item.read).length;

  return (
    <section className="notification-center">
      <div className="notification-heading">
        <div><span className="eyebrow">UPDATES</span><h3><Bell size={18} /> Notification center</h3><p>User-targeted alerts and company-wide announcements.</p></div>
        <div className="notification-actions">
          <button className={unreadOnly ? "secondary-button active-filter" : "secondary-button"} onClick={() => setUnreadOnly(value => !value)}>{unreadOnly ? "View all" : "Unread only"}</button>
          <button className="secondary-button" onClick={() => void load()} disabled={loading}><RefreshCw size={14} /> Refresh</button>
        </div>
      </div>
      {error && <div className="alert-error">{error}</div>}
      <div className="notification-summary">
        <span>{items.length} displayed</span><strong>{unreadCount} unread</strong>
        {unreadCount > 0 && <button onClick={() => void markAllRead()} disabled={busyId !== null}><CheckCheck size={14} /> Mark all as read</button>}
      </div>
      {loading ? <div className="empty-state">Loading notifications...</div> : items.length === 0 ? <div className="empty-state">No notifications in this view.</div> :
        <div className="notification-list">{items.map(item => <article key={item.id} className={item.read ? "notification-item is-read" : "notification-item"}>
          <span className={`notification-severity severity-${item.severity}`}></span>
          <div className="notification-copy">
            <div className="notification-title"><strong>{item.title}</strong><time>{new Date(item.created_at).toLocaleString("en-US")}</time></div>
            <p>{item.message}</p>
            <small>{item.user_id === null ? "Company-wide announcement" : "Personal notification"}</small>
          </div>
          {!item.read && <button className="notification-read" onClick={() => void markRead(item.id)} disabled={busyId !== null}><Check size={14} />{busyId === item.id ? "Saving..." : "Mark as read"}</button>}
        </article>)}</div>
      }
    </section>
  );
}
