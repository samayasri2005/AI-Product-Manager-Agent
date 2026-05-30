export type AgentProgress = {
  agent: string;
  status: "queued" | "running" | "completed" | "failed";
  message?: string | null;
};

export type Project = {
  id: string;
  idea: string;
  status: string;
  current_agent?: string | null;
  progress: AgentProgress[];
  result?: Record<string, unknown> | null;
  error?: string | null;
};
