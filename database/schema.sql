CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE IF NOT EXISTS startup_projects (
  id UUID PRIMARY KEY,
  idea TEXT NOT NULL,
  status VARCHAR(32) NOT NULL DEFAULT 'queued',
  current_agent VARCHAR(128),
  progress JSONB NOT NULL DEFAULT '[]'::jsonb,
  result JSONB,
  error TEXT,
  created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
);

CREATE INDEX IF NOT EXISTS idx_startup_projects_created_at ON startup_projects(created_at DESC);
CREATE INDEX IF NOT EXISTS idx_startup_projects_status ON startup_projects(status);
