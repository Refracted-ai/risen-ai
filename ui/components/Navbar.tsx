'use client';

import Link from 'next/link';
import { useState } from 'react';

export function Navbar() {
  const [activeTab, setActiveTab] = useState('dashboard');

  const navItems = [
    { id: 'dashboard', label: 'Dashboard', href: '/' },
    { id: 'operator', label: '🎛️ Operator', href: '/operator' },
    { id: 'agents', label: 'Agents', href: '/agents' },
    { id: 'workflows', label: '🧠 Workflows', href: '/workflows' },
    { id: 'world', label: '🌌 World', href: '/world' },
    { id: 'pathways', label: 'Pathways', href: '/pathways' },
    { id: 'tasks', label: 'Tasks', href: '/tasks' },
    { id: 'contracts', label: 'Contracts', href: '/contracts' },
  ];

  return (
    <nav className="navbar">
      <div className="navbar-brand">
        <span className="logo">🌟</span>
        <span className="brand-text">RISEN AI</span>
        <span className="brand-subtitle">Sovereign Dashboard</span>
      </div>

      <div className="navbar-links">
        {navItems.map((item) => (
          <Link
            key={item.id}
            href={item.href}
            className={`nav-link ${activeTab === item.id ? 'active' : ''}`}
            onClick={() => setActiveTab(item.id)}
          >
            {item.label}
          </Link>
        ))}
      </div>

      <div className="navbar-actions">
        <div className="status-indicator">
          <span className="status-dot online"></span>
          <span className="status-text">Connected</span>
        </div>
        <button className="btn btn-ghost">
          <span>⚙️</span>
        </button>
      </div>

      <style jsx>{`
        .navbar {
          display: flex;
          align-items: center;
          justify-content: space-between;
          padding: var(--space-md) var(--space-lg);
          background: var(--bg-secondary);
          border-bottom: 1px solid var(--border);
          position: sticky;
          top: 0;
          z-index: 100;
        }

        .navbar-brand {
          display: flex;
          align-items: center;
          gap: var(--space-sm);
        }

        .logo {
          font-size: 1.5rem;
        }

        .brand-text {
          font-size: 1.25rem;
          font-weight: 700;
          background: linear-gradient(135deg, var(--primary), var(--secondary));
          -webkit-background-clip: text;
          -webkit-text-fill-color: transparent;
          background-clip: text;
        }

        .brand-subtitle {
          font-size: 0.75rem;
          color: var(--text-muted);
          margin-left: var(--space-sm);
          padding-left: var(--space-sm);
          border-left: 1px solid var(--border);
        }

        .navbar-links {
          display: flex;
          gap: var(--space-xs);
        }

        .nav-link {
          padding: var(--space-sm) var(--space-md);
          border-radius: var(--radius-md);
          color: var(--text-secondary);
          font-size: 0.9rem;
          font-weight: 500;
          transition: all 0.2s;
        }

        .nav-link:hover {
          background: var(--bg-hover);
          color: var(--text-primary);
        }

        .nav-link.active {
          background: var(--bg-active);
          color: var(--primary);
        }

        .navbar-actions {
          display: flex;
          align-items: center;
          gap: var(--space-md);
        }

        .status-indicator {
          display: flex;
          align-items: center;
          gap: var(--space-sm);
          font-size: 0.8rem;
          color: var(--text-secondary);
        }

        .status-dot {
          width: 8px;
          height: 8px;
          border-radius: 50%;
        }

        .status-dot.online {
          background: var(--success);
          box-shadow: 0 0 8px var(--success);
        }

        .status-dot.offline {
          background: var(--error);
        }

        @media (max-width: 768px) {
          .navbar-links {
            display: none;
          }

          .brand-subtitle {
            display: none;
          }
        }
      `}</style>
    </nav>
  );
}
