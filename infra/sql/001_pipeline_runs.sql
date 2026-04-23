CREATE TABLE IF NOT EXISTS pipeline_runs (
  run_id TEXT PRIMARY KEY,
  request_id TEXT UNIQUE NOT NULL,
  run_mode TEXT NOT NULL,
  scope TEXT NOT NULL,
  status TEXT NOT NULL,
  source_filters JSONB NOT NULL,
  keys JSONB NOT NULL,
  options JSONB NOT NULL,
  started_at TIMESTAMPTZ NOT NULL,
  finished_at TIMESTAMPTZ,
  error_summary TEXT
);
