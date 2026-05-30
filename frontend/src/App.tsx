import { useEffect, useState, useTransition } from "react";
import { Download, FileJson, FileText, Rocket, Send } from "lucide-react";
import { createProject, exportUrl, getProject } from "./lib/api";
import type { Project } from "./lib/types";

const tabs = [
  ["market_research", "Market Research"],
  ["prd", "PRD"],
  ["features", "Features"],
  ["architecture", "Architecture"],
  ["database", "Database"],
  ["apis", "APIs"],
  ["ai_design", "AI Design"],
  ["security", "Security"],
  ["costs", "Costs"],
  ["roadmap", "Roadmap"]
] as const;

export function App() {
  const [idea, setIdea] = useState("Build an AI-powered expense tracker for students.");
  const [project, setProject] = useState<Project | null>(null);
  const [activeTab, setActiveTab] = useState<(typeof tabs)[number][0]>("market_research");
  const [error, setError] = useState<string | null>(null);
  const [isPending, startTransition] = useTransition();

  useEffect(() => {
    if (!project || ["completed", "failed"].includes(project.status)) return;
    const timer = window.setInterval(async () => {
      try {
        const nextProject = await getProject(project.id);
        startTransition(() => {
          setProject(nextProject);
          setError(null);
        });
      } catch (pollError) {
        setError(pollError instanceof Error ? pollError.message : "Polling failed");
      }
    }, 1400);
    return () => window.clearInterval(timer);
  }, [project]);


  async function handleGenerate() {
    setError(null);
    const trimmed = idea.trim();
    if (trimmed.length < 8) {
      setError("Enter a more specific startup or product idea.");
      return;
    }
    try {
      const created = await createProject(trimmed);
      setProject(created);
      setActiveTab("market_research");
    } catch (createError) {
      setError(createError instanceof Error ? createError.message : "Generation failed");
    }
  }

  const result = project?.result as Record<string, unknown> | undefined;

  return (
    <main className="app-shell">
      <section className="workspace">
        <aside className="control-panel">
          <div className="brand-row">
            <div className="brand-mark">
              <Rocket size={20} />
            </div>
            <div>
              <h1>AI Startup Builder</h1>
              <p>Multi-agent planning workspace</p>
            </div>
          </div>

          <label htmlFor="idea">Startup idea</label>
          <textarea
            id="idea"
            value={idea}
            onChange={(event) => setIdea(event.target.value)}
            placeholder="Describe the product, market, target user, and constraints."
          />
          <button className="primary-action" onClick={handleGenerate} disabled={isPending || project?.status === "running"}>
            <Send size={18} />
            Generate report
          </button>
          {error && <p className="error-text">{error}</p>}

          {project && (
            <div className="status-block">
              <div className="status-header">
                <span>Status</span>
                <strong>{project.status}</strong>
              </div>
              <div className="agent-list">
                {project.progress.map((item) => (
                  <div className={`agent-row ${item.status}`} key={item.agent}>
                    <span>{item.agent}</span>
                    <small>{item.status}</small>
                  </div>
                ))}
              </div>
            </div>
          )}
        </aside>

        <section className="result-panel">
          {!project && (
            <div className="empty-state">
              <h2>Enter an idea to generate a complete build plan.</h2>
              <p>The orchestrator will run research, PRD, planning, architecture, database, API, AI, security, cost, and roadmap agents in sequence.</p>
            </div>
          )}

          {project && !result && (
            <div className="progress-view">
              <h2>{project.current_agent ?? "Queued"}</h2>
              <p>{project.status === "failed" ? project.error : "Agents are producing structured startup planning artifacts."}</p>
              <div className="progress-track">
                {project.progress.map((item) => (
                  <span className={item.status} key={item.agent} title={item.agent} />
                ))}
              </div>
            </div>
          )}

          {project && result && (
            <>
              {project.status === "running" && (
                <div className="running-banner">
                  <div className="banner-loader" />
                  <span>AI agents are running: currently executing <strong>{project.current_agent}</strong>...</span>
                </div>
              )}
              <div className="result-toolbar">
                <div>
                  <p>Generated report</p>
                  <h2>{project.idea}</h2>
                </div>
                {project.status === "completed" && (
                  <div className="export-actions">
                    <a href={exportUrl(project.id, "json")} target="_blank" rel="noreferrer" title="Export JSON">
                      <FileJson size={18} />
                    </a>
                    <a href={exportUrl(project.id, "markdown")} target="_blank" rel="noreferrer" title="Export Markdown">
                      <FileText size={18} />
                    </a>
                    <a href={exportUrl(project.id, "pdf")} target="_blank" rel="noreferrer" title="Export PDF">
                      <Download size={18} />
                    </a>
                  </div>
                )}
              </div>
              <nav className="tab-strip">
                {tabs.map(([key, label]) => {
                  const hasData = result[key] !== undefined;
                  const isCurrent = project.current_agent === label;
                  return (
                    <button
                      className={`${activeTab === key ? "active" : ""} ${!hasData ? "pending-tab" : ""}`}
                      key={key}
                      onClick={() => setActiveTab(key)}
                    >
                      {label} {!hasData && (isCurrent ? "⚙️" : "⏳")}
                    </button>
                  );
                })}
              </nav>
              <ReportSection data={result[activeTab]} agentName={tabs.find(t => t[0] === activeTab)?.[1] ?? ""} />
            </>
          )}
        </section>
      </section>
    </main>
  );
}

function ReportSection({ data, agentName }: { data: unknown; agentName: string }) {
  if (data === undefined) {
    return (
      <div className="report-section loading-section">
        <div className="pulse-loader" />
        <p>The <strong>{agentName}</strong> is queued or currently generating this planning section...</p>
      </div>
    );
  }
  return (
    <div className="report-section">
      <pre>{JSON.stringify(data, null, 2)}</pre>
    </div>
  );
}

