CREATE EXTENSION IF NOT EXISTS vector;

CREATE TABLE identities(
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  emp_code TEXT,
  full_name TEXT,
  status TEXT DEFAULT 'active'
);

CREATE TABLE face_embeddings(
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  identity_id UUID REFERENCES identities(id),
  embedding VECTOR(512)
);

CREATE TABLE recognition_logs(
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  identity_id UUID,
  camera_id TEXT,
  confidence FLOAT,
  created_at TIMESTAMP DEFAULT now()
);

CREATE UNIQUE INDEX IF NOT EXISTS uq_emp_code ON identities(emp_code);
