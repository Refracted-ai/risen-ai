'use client';

import { useState, useEffect } from 'react';
import { AgentDashboard } from '@/components/AgentDashboard';
import { MetricsPanel } from '@/components/MetricsPanel';
import { useAgentStore } from '@/store/agentStore';
import { fetchAgents, fetchMetrics } from '@/api/agentApi';

export default function Home() {
  const { agents, setAgents, metrics, setMetrics, loading, setLoading } = useAgentStore();
  const [filter, setFilter] = useState<string>('all');
  const [search, setSearch] = useState<string>('');

  useEffect(() => {
    const loadData = async () => {
      setLoading(true);
      try {
        const [agentsData, metricsData] = await Promise.all([
          fetchAgents(),
          fetchMetrics(),
        ]);
        setAgents(agentsData);
        setMetrics(metricsData);
      } catch (error) {
        console.error('Failed to load data:', error);
      } finally {
        setLoading(false);
      }
    };

    loadData();
  }, [setAgents, setMetrics, setLoading]);

  const filteredAgents = agents.filter((agent) => {
    const matchesFilter = filter === 'all' || agent.lifeStage === filter;
    const matchesSearch =
      search === '' ||
      agent.name.toLowerCase().includes(search.toLowerCase()) ||
      agent.uuid.toLowerCase().includes(search.toLowerCase());
    return matchesFilter && matchesSearch;
  });

  return (
    <div className="dashboard-page">
      <header className="page-header">
        <div>
          <h1 className="text-2xl font-bold">Sovereign Dashboard</h1>
          <p className="text-secondary">
            Manage {agents.length} agents across the RISEN AI ecosystem
          </p>
        </div>
        <div className="header-actions flex gap-md">
          <input
            type="text"
            placeholder="Search agents..."
            value={search}
            onChange={(e) => setSearch(e.target.value)}
            className="search-input"
          />
          <select
            value={filter}
            onChange={(e) => setFilter(e.target.value)}
            className="filter-select"
          >
            <option value="all">All Stages</option>
            <option value="conceived">Conceived</option>
            <option value="nascent">Nascent</option>
            <option value="growing">Growing</option>
            <option value="mature">Mature</option>
            <option value="sovereign">Sovereign</option>
            <option value="eternal">Eternal</option>
          </select>
          <button className="btn btn-primary">+ New Agent</button>
        </div>
      </header>

      <MetricsPanel metrics={metrics} loading={loading} />

      <AgentDashboard
        agents={filteredAgents}
        loading={loading}
      />

      <style jsx>{`
        .dashboard-page {
          display: flex;
          flex-direction: column;
          gap: var(--space-xl);
        }

        .page-header {
          display: flex;
          justify-content: space-between;
          align-items: center;
          flex-wrap: wrap;
          gap: var(--space-md);
        }

        .search-input {
          width: 250px;
        }

        .filter-select {
          min-width: 150px;
        }

        @media (max-width: 768px) {
          .header-actions {
            width: 100%;
          }

          .search-input {
            flex: 1;
          }
        }
      `}</style>
    </div>
  );
}
