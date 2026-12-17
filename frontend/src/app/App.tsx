import { Activity, Boxes, ChartNoAxesCombined, Factory, Leaf, ShoppingCart, Wallet } from "lucide-react";

const modules = [
  { name: "Financeiro", description: "Contas, caixa e fluxo financeiro", icon: Wallet, status: "Planejado" },
  { name: "Estoque", description: "Produtos, depósitos e movimentações", icon: Boxes, status: "Planejado" },
  { name: "Compras e vendas", description: "Fornecedores, clientes e pedidos", icon: ShoppingCart, status: "Planejado" },
  { name: "Agricultura", description: "Propriedades, safras e atividades", icon: Leaf, status: "Planejado" },
  { name: "Indústria", description: "Produção, materiais e apontamentos", icon: Factory, status: "Planejado" },
  { name: "Operações", description: "Equipes, ativos e serviços", icon: Activity, status: "Planejado" },
];

export default function App() {
  return (
    <main className="shell">
      <aside className="sidebar">
        <div className="brand"><span className="brand-mark">CS</span><div><strong>CS-ERP</strong><small>Gestão integrada</small></div></div>
        <nav aria-label="Navegação principal">
          <a className="active" href="#visao-geral"><ChartNoAxesCombined size={18} /> Visão geral</a>
          {modules.map(({ name, icon: Icon }) => <a key={name} href="#modulos"><Icon size={18} /> {name}</a>)}
        </nav>
        <div className="sidebar-foot">Plataforma em desenvolvimento</div>
      </aside>
      <section className="content" id="visao-geral">
        <header className="topbar"><div><span className="eyebrow">PLATAFORMA EMPRESARIAL</span><h1>Visão geral</h1></div><span className="environment">Ambiente de desenvolvimento</span></header>
        <section className="welcome">
          <div><span className="eyebrow">BEM-VINDO AO CS-ERP</span><h2>Gestão conectada em um só lugar.</h2><p>Uma base modular para integrar processos, informações e operações da empresa.</p></div>
          <div className="welcome-mark">CS</div>
        </section>
        <div className="section-heading" id="modulos"><div><h2>Módulos do sistema</h2><p>Domínios previstos para a plataforma.</p></div><span className="count">06 módulos</span></div>
        <section className="module-grid">
          {modules.map(({ name, description, icon: Icon, status }) => <article className="module-card" key={name}><div className="module-icon"><Icon size={21} /></div><span className="module-status">{status}</span><h3>{name}</h3><p>{description}</p></article>)}
        </section>
        <footer>CS-ERP · Fundação técnica 0.1.0</footer>
      </section>
    </main>
  );
}
