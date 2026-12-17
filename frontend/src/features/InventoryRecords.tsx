import { useCallback, useEffect, useState, type FormEvent } from "react";
import { ArrowDownToLine, ArrowUpFromLine, Boxes, Plus, RefreshCw, Search, Users } from "lucide-react";
import { api } from "../services/api";

type Contact = { id: number; code: string; name: string; document: string | null; email: string | null; phone: string | null; city: string | null; state: string | null; active: boolean };
type Product = { id: number; sku: string; name: string; unit: string; sale_price: string; cost_price: string; active: boolean };
type Warehouse = { id: number; code: string; name: string; location: string | null; active: boolean };
type StockBalance = { product_id: number; sku: string; product_name: string; warehouse_id: number; warehouse_name: string; quantity: string };
type StockMovement = { id: number; product_id: number; warehouse_id: number; kind: string; quantity: string; reference: string | null; notes: string | null; created_at: string };
type InventoryTab = "products" | "customers" | "suppliers" | "warehouses" | "balances" | "movements";

const tabs: { id: InventoryTab; label: string }[] = [
  { id: "products", label: "Products" },
  { id: "customers", label: "Customers" },
  { id: "suppliers", label: "Suppliers" },
  { id: "warehouses", label: "Warehouses" },
  { id: "balances", label: "Stock balances" },
  { id: "movements", label: "Movements" }
];

const formatCurrency = (value: string | number) =>
  Number(value).toLocaleString("en-US", { style: "currency", currency: "BRL" });

export default function InventoryRecords() {
  const [activeTab, setActiveTab] = useState<InventoryTab>("products");
  const [customers, setCustomers] = useState<Contact[]>([]);
  const [suppliers, setSuppliers] = useState<Contact[]>([]);
  const [products, setProducts] = useState<Product[]>([]);
  const [warehouses, setWarehouses] = useState<Warehouse[]>([]);
  const [balances, setBalances] = useState<StockBalance[]>([]);
  const [movements, setMovements] = useState<StockMovement[]>([]);
  const [formOpen, setFormOpen] = useState(false);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);
  const [error, setError] = useState("");
  const [notice, setNotice] = useState("");
  const [query, setQuery] = useState("");

  const load = useCallback(async () => {
    setLoading(true);
    setError("");
    try {
      const [customerRows, supplierRows, productRows, warehouseRows, balanceRows, movementRows] = await Promise.all([
        api<Contact[]>("/customers"),
        api<Contact[]>("/suppliers"),
        api<Product[]>("/products"),
        api<Warehouse[]>("/warehouses"),
        api<StockBalance[]>("/inventory/stock"),
        api<StockMovement[]>("/inventory/movements")
      ]);
      setCustomers(customerRows);
      setSuppliers(supplierRows);
      setProducts(productRows);
      setWarehouses(warehouseRows);
      setBalances(balanceRows);
      setMovements(movementRows);
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Unable to load master data and inventory.");
    } finally {
      setLoading(false);
    }
  }, []);

  useEffect(() => { void load(); }, [load]);

  const matches = (...values: (string | null | undefined)[]) =>
    values.join(" ").toLocaleLowerCase("en-US").includes(query.toLocaleLowerCase("en-US"));

  async function save(event: FormEvent<HTMLFormElement>) {
    event.preventDefault();
    setSaving(true);
    setError("");
    setNotice("");
    const formData = new FormData(event.currentTarget);
    const value = (key: string) => String(formData.get(key) || "");
    let endpoint = "";
    let payload: Record<string, unknown> = {};

    if (activeTab === "products") {
      endpoint = "/products";
      payload = {
        sku: value("code"),
        name: value("name"),
        description: value("description") || null,
        unit: value("unit") || "UN",
        sale_price: value("sale_price") || "0",
        cost_price: value("cost_price") || "0"
      };
    } else if (activeTab === "customers" || activeTab === "suppliers") {
      endpoint = activeTab === "customers" ? "/customers" : "/suppliers";
      payload = {
        code: value("code"),
        name: value("name"),
        document: value("document") || null,
        email: value("email") || null,
        phone: value("phone") || null,
        city: value("city") || null,
        state: value("state").toUpperCase() || null
      };
    } else if (activeTab === "warehouses") {
      endpoint = "/warehouses";
      payload = { code: value("code"), name: value("name"), location: value("location") || null };
    } else {
      endpoint = "/inventory/movements";
      payload = {
        product_id: Number(value("product_id")),
        warehouse_id: Number(value("warehouse_id")),
        kind: value("kind"),
        quantity: value("quantity"),
        reference: value("reference") || null,
        notes: value("notes") || null
      };
    }

    try {
      await api(endpoint, { method: "POST", body: JSON.stringify(payload) });
      setFormOpen(false);
      setNotice(activeTab === "movements" ? "Inventory movement recorded." : "Record created successfully.");
      await load();
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Unable to save the data.");
    } finally {
      setSaving(false);
    }
  }

  function renderTable() {
    if (activeTab === "products") return <table><thead><tr><th>Product</th><th>SKU</th><th>Unit</th><th>Cost</th><th>Sales price</th><th>Status</th></tr></thead><tbody>
      {products.filter(item => matches(item.name, item.sku, item.unit)).map(item => <tr key={item.id}><td><strong>{item.name}</strong></td><td>{item.sku}</td><td>{item.unit}</td><td>{formatCurrency(item.cost_price)}</td><td>{formatCurrency(item.sale_price)}</td><td>{item.active ? "Active" : "Inactive"}</td></tr>)}
    </tbody></table>;

    if (activeTab === "customers" || activeTab === "suppliers") {
      const rows = activeTab === "customers" ? customers : suppliers;
      return <table><thead><tr><th>Name</th><th>Code</th><th>Tax ID</th><th>Email</th><th>Phone</th><th>Location</th></tr></thead><tbody>
        {rows.filter(item => matches(item.name, item.code, item.document, item.email, item.phone, item.city, item.state)).map(item => <tr key={item.id}><td><strong>{item.name}</strong></td><td>{item.code}</td><td>{item.document || "—"}</td><td>{item.email || "—"}</td><td>{item.phone || "—"}</td><td>{[item.city, item.state].filter(Boolean).join(" / ") || "—"}</td></tr>)}
      </tbody></table>;
    }

    if (activeTab === "warehouses") return <table><thead><tr><th>Warehouse</th><th>Code</th><th>Location</th><th>Status</th></tr></thead><tbody>
      {warehouses.filter(item => matches(item.name, item.code, item.location)).map(item => <tr key={item.id}><td><strong>{item.name}</strong></td><td>{item.code}</td><td>{item.location || "—"}</td><td>{item.active ? "Active" : "Inactive"}</td></tr>)}
    </tbody></table>;

    if (activeTab === "balances") return <table><thead><tr><th>Product</th><th>SKU</th><th>Warehouse</th><th>Quantity</th></tr></thead><tbody>
      {balances.filter(item => matches(item.product_name, item.sku, item.warehouse_name)).map((item, index) => <tr key={index}><td><strong>{item.product_name}</strong></td><td>{item.sku}</td><td>{item.warehouse_name}</td><td>{Number(item.quantity).toLocaleString("en-US")}</td></tr>)}
    </tbody></table>;

    return <table><thead><tr><th>Date</th><th>Product</th><th>Warehouse</th><th>Type</th><th>Quantity</th><th>Reference</th></tr></thead><tbody>
      {movements.filter(item => matches(item.kind, item.reference, item.notes, products.find(product => product.id === item.product_id)?.name, warehouses.find(warehouse => warehouse.id === item.warehouse_id)?.name)).map(item => <tr key={item.id}><td>{new Date(item.created_at).toLocaleDateString("en-US")}</td><td>{products.find(product => product.id === item.product_id)?.name || `#${item.product_id}`}</td><td>{warehouses.find(warehouse => warehouse.id === item.warehouse_id)?.name || `#${item.warehouse_id}`}</td><td>{({ entrada: "Receipt", saida: "Issue", ajuste: "Adjustment" } as Record<string, string>)[item.kind] || item.kind}</td><td>{Number(item.quantity).toLocaleString("en-US")}</td><td>{item.reference || "—"}</td></tr>)}
    </tbody></table>;
  }

  const currentCount = activeTab === "products" ? products.length : activeTab === "customers" ? customers.length : activeTab === "suppliers" ? suppliers.length : activeTab === "warehouses" ? warehouses.length : activeTab === "balances" ? balances.length : movements.length;

  return (
    <section className="stock-workspace">
      <div className="workspace-heading">
        <div><span className="eyebrow">MASTER DATA AND INVENTORY CONTROL</span><h2>Products and inventory</h2><p>Manage items, business partners, warehouses, and inventory movements.</p></div>
        <div className="finance-actions">
          <button className="secondary-button" onClick={() => void load()} disabled={loading}><RefreshCw size={15} /> Refresh</button>
          <button className="primary-button compact" onClick={() => setFormOpen(value => !value)}><Plus size={15} /> New {activeTab === "movements" || activeTab === "balances" ? "movement" : "record"}</button>
        </div>
      </div>

      <div className="stock-tabs">{tabs.map(tab => <button key={tab.id} className={activeTab === tab.id ? "active" : ""} onClick={() => { setActiveTab(tab.id); setFormOpen(false); setError(""); setNotice(""); }}>{tab.label}</button>)}</div>
      {error && <div className="alert-error" role="alert">{error}</div>}
      {notice && <div className="finance-success" role="status">{notice}</div>}

      <div className="stats-grid stock-stats">
        <article><span><Boxes size={15} /> Active products</span><strong>{products.filter(item => item.active).length}</strong><small>Registered items</small></article>
        <article><span><ArrowDownToLine size={15} /> Active warehouses</span><strong>{warehouses.filter(item => item.active).length}</strong><small>Storage locations</small></article>
        <article><span><ArrowUpFromLine size={15} /> Movements</span><strong>{movements.length}</strong><small>Latest retrieved records</small></article>
        <article><span><Users size={15} /> Business partners</span><strong>{customers.length + suppliers.length}</strong><small>Customers and suppliers</small></article>
      </div>

      {formOpen && <form className="data-form stock-form" onSubmit={save}>
        <h3>{activeTab === "movements" ? "Record inventory movement" : activeTab === "products" ? "Create product" : activeTab === "warehouses" ? "Create warehouse" : activeTab === "customers" ? "Create customer" : "Create supplier"}</h3>
        {activeTab === "products" ? <>
          <label>SKU<input name="code" required pattern="[A-Za-z0-9_.-]+" /></label>
          <label>Product name<input name="name" required minLength={2} /></label>
          <label>Unit<input name="unit" defaultValue="UN" required /></label>
          <label>Cost price<input name="cost_price" type="number" min="0" step="0.01" defaultValue="0" /></label>
          <label>Sales price<input name="sale_price" type="number" min="0" step="0.01" defaultValue="0" /></label>
          <label className="wide-field">Description<input name="description" /></label>
        </> : activeTab === "customers" || activeTab === "suppliers" ? <>
          <label>Code<input name="code" required pattern="[A-Za-z0-9_-]+" /></label>
          <label>Name<input name="name" required minLength={2} /></label>
          <label>Tax ID<input name="document" /></label>
          <label>Email<input name="email" type="email" /></label>
          <label>Phone<input name="phone" /></label>
          <label>City<input name="city" /></label>
          <label>State<input name="state" minLength={2} maxLength={2} /></label>
        </> : activeTab === "warehouses" ? <>
          <label>Code<input name="code" required pattern="[A-Za-z0-9_-]+" /></label>
          <label>Warehouse name<input name="name" required minLength={2} /></label>
          <label className="wide-field">Location<input name="location" /></label>
        </> : <>
          <label>Product<select name="product_id" required defaultValue=""><option value="" disabled>Select a product</option>{products.filter(item => item.active).map(item => <option key={item.id} value={item.id}>{item.sku} — {item.name}</option>)}</select></label>
          <label>Warehouse<select name="warehouse_id" required defaultValue=""><option value="" disabled>Select a warehouse</option>{warehouses.filter(item => item.active).map(item => <option key={item.id} value={item.id}>{item.code} — {item.name}</option>)}</select></label>
          <label>Movement type<select name="kind" defaultValue="entrada"><option value="entrada">Receipt</option><option value="saida">Issue</option><option value="ajuste">Adjustment</option></select></label>
          <label>Quantity<input name="quantity" type="number" min="0.001" step="0.001" required /></label>
          <label>Reference document<input name="reference" /></label>
          <label className="wide-field">Notes<input name="notes" /></label>
        </>}
        <div className="form-actions"><button type="button" className="secondary-button" onClick={() => setFormOpen(false)}>Cancel</button><button className="primary-button" disabled={saving}>{saving ? "Saving..." : "Save"}</button></div>
      </form>}

      <div className="finance-list-head">
        <div><h3>{tabs.find(tab => tab.id === activeTab)?.label}</h3><p>Information updated directly through the CS-ERP API.</p></div>
        <div className="stock-list-tools">
          <div className="search-box"><Search size={15} /><input aria-label="Search this section" placeholder="Search this section..." value={query} onChange={event => setQuery(event.target.value)} /></div>
          <span className="stock-count">{currentCount} records</span>
        </div>
      </div>
      {loading ? <div className="empty-state">Loading records...</div> : <div className="data-table">{renderTable()}{currentCount === 0 && <div className="empty-state">No records registered in this section.</div>}</div>}
      <p className="workspace-note">Master data and movements respect company-level isolation. Issues that exceed the available balance are rejected by the API.</p>
    </section>
  );
}
