CREATE TABLE users (
  id SERIAL PRIMARY KEY,
  email VARCHAR(255) UNIQUE NOT NULL,
  hashed_password VARCHAR(255) NOT NULL,
  full_name VARCHAR(255),
  permission_mode VARCHAR(20) NOT NULL DEFAULT 'ask',
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE oauth_tokens (
  id SERIAL PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  provider VARCHAR(50) NOT NULL,
  access_token TEXT NOT NULL,
  refresh_token TEXT,
  expires_at TIMESTAMP
);

CREATE TABLE financial_accounts (
  id SERIAL PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  institution VARCHAR(255) NOT NULL,
  encrypted_access_token TEXT NOT NULL
);

CREATE TABLE transactions (
  id SERIAL PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  plaid_txn_id VARCHAR(120) UNIQUE,
  amount NUMERIC(12,2) NOT NULL,
  merchant_name VARCHAR(255),
  category VARCHAR(120),
  txn_date TIMESTAMP NOT NULL
);

CREATE TABLE budgets (
  id SERIAL PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  category VARCHAR(120) NOT NULL,
  monthly_limit NUMERIC(12,2) NOT NULL
);

CREATE TABLE feedback (
  id SERIAL PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  task_type VARCHAR(100) NOT NULL,
  acceptable BOOLEAN NOT NULL DEFAULT TRUE,
  comments TEXT,
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);

CREATE TABLE activity_logs (
  id SERIAL PRIMARY KEY,
  user_id INTEGER NOT NULL REFERENCES users(id),
  action_type VARCHAR(100) NOT NULL,
  status VARCHAR(50) NOT NULL,
  details TEXT,
  created_at TIMESTAMP NOT NULL DEFAULT NOW()
);
