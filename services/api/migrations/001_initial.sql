-- Initial MVP schema for Haqiqa
create table if not exists investigations (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists workspaces (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists artifacts (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists sources (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists provenance_records (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists entities (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists relationships (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists claims (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists reviews (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists redactions (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists locations (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists export_packages (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
create table if not exists audit_events (id text primary key, payload jsonb not null default '{}'::jsonb, created_at timestamptz not null default now());
