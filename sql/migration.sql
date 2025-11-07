\
-- migration.sql
-- PostgreSQL migration for System Owner features (demo)

-- 1. Add is_super_owner column to users
ALTER TABLE users ADD COLUMN IF NOT EXISTS is_super_owner BOOLEAN DEFAULT FALSE;

-- 2. Create ui_components table
CREATE TABLE IF NOT EXISTS ui_components (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  key TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  parent_id UUID NULL,
  is_active BOOLEAN DEFAULT TRUE,
  is_visible BOOLEAN DEFAULT TRUE,
  created_at TIMESTAMP DEFAULT now(),
  updated_at TIMESTAMP DEFAULT now()
);

-- 3. Create subscription_codes table
CREATE TABLE IF NOT EXISTS subscription_codes (
  id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
  code TEXT UNIQUE NOT NULL,
  plan_type TEXT NOT NULL,
  duration_days INT NOT NULL,
  issued_by UUID NOT NULL,
  issued_at TIMESTAMP DEFAULT now(),
  expires_at TIMESTAMP,
  is_used BOOLEAN DEFAULT FALSE,
  used_by UUID NULL,
  used_at TIMESTAMP NULL,
  is_revoked BOOLEAN DEFAULT FALSE,
  notes TEXT
);

-- 4. Insert system_owner role if roles table exists
INSERT INTO roles (id, name, description, created_at)
VALUES (gen_random_uuid(), 'system_owner', 'Owner with full system control', now())
ON CONFLICT (name) DO NOTHING;

-- NOTE: To create the owner user, generate a password hash locally (bcrypt/argon2) and insert it:
-- INSERT INTO users (id, username, full_name, email, password_hash, role_id, is_super_owner, created_at)
-- VALUES (gen_random_uuid(), 'malek2025', 'مالك النظام', 'owner@example.com', '<PASSWORD_HASH_HERE>', (SELECT id FROM roles WHERE name='system_owner' LIMIT 1), true, now());
