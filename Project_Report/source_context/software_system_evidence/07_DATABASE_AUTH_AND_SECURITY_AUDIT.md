# Database Architecture, Authentication & Security Audit Report

> **Project Title:** Risk-Aware and Explainable AI for Solar-Integrated Residential Energy Management Under Forecast Uncertainty: An IoT-Enabled Framework  
> **System Identity:** Solar-Aware HEMS  
> **Audit Status:** `[VERIFIED]` (Independently audited against SQL migration scripts, Supabase client factories, and 6 passing Auth/Admin Pytest cases)  
> **Audit Date:** August 2026  
> **Document Role:** Authoritative specification of the 10-table PostgreSQL relational schema, Row Level Security (RLS) policies, administrative approval state machine, and session isolation.

---

## 1. Relational Database Schema Topology (Supabase PostgreSQL)

The data persistence layer is hosted on managed Supabase PostgreSQL across **10 dedicated tables**:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                     SUPABASE RELATIONAL SCHEMA MAP                                     │
├───────────────────────┬───────────────────────────────────┬────────────────────────────────────────────┤
│ Table Identifier      │ Primary Key & Foreign Keys        │ Core Functional Role                       │
├───────────────────────┼───────────────────────────────────┼────────────────────────────────────────────┤
│ `profiles`            │ `id` (UUID PK -> auth.users.id)   │ RBAC role and administrative approval state│
│ `sensor_readings`     │ `id` (UUID PK, timestamp indexed) │ Immutable time-series IoT sensor telemetry │
│ `device_status`       │ `(device_id, load_id)` Composite  │ Live relay state and in-flight command log │
│ `user_solar_estimates`│ `date` (DATE UNIQUE, PK)          │ Daily user/AI solar generation accounting  │
│ `chat_messages`       │ `id` (UUID PK, user_id FK)        │ Persistent multi-turn SolarMate AI history │
│ `device_requests`     │ `id` (UUID PK, timestamp indexed) │ Appliance scheduling query audit trail     │
│ `user_actions`        │ `id` (UUID PK, timestamp indexed) │ Manual relay override audit log            │
│ `solar_predictions`   │ `id` (UUID PK, timestamp indexed) │ Cached 24-hour solar forecast horizons     │
│ `load_predictions`    │ `id` (UUID PK, timestamp indexed) │ Cached 24-hour load forecast horizons      │
│ `shap_explanations`   │ `id` (UUID PK, timestamp indexed) │ Persistent feature attribution records     │
└───────────────────────┴───────────────────────────────────┴────────────────────────────────────────────┘
```

---

## 2. Table-by-Table Data Dictionary

### 2.1 `profiles` (User RBAC & Approval State)
- `id` (UUID, Primary Key, Foreign Key referencing `auth.users.id` on delete cascade).
- `email` (TEXT, NOT NULL, UNIQUE).
- `full_name` (TEXT).
- `role` (TEXT, Check: `role IN ('admin', 'user')`, Default: `'user'`).
- `status` (TEXT, Check: `status IN ('approved', 'pending', 'rejected')`, Default: `'pending'`).
- `created_at`, `updated_at` (TIMESTAMPTZ, Default: `NOW()`).

### 2.2 `sensor_readings` (Physical Hardware Telemetry)
- `id` (UUID, Primary Key, Default: `gen_random_uuid()`).
- `device_id` (TEXT, NOT NULL, Default: `'esp32_main'`).
- `voltage_rms` (NUMERIC(6,2), Volts RMS).
- `current_rms` (NUMERIC(6,3), Amperes RMS).
- `real_power_w` (NUMERIC(8,2), Synchronous Real Power in Watts).
- `apparent_power_va` (NUMERIC(8,2), Volt-Amperes).
- `power_factor` (NUMERIC(4,3), Active power factor $-1.000$ to $+1.000$).
- `temperature_c` (NUMERIC(4,1), DHT22 Dry-bulb Temperature in °C).
- `humidity_pct` (NUMERIC(4,1), DHT22 Relative Humidity %).
- `energy_accum_kwh` (NUMERIC(10,4), Cumulative hardware trapezoidal energy).
- `sample_count` (INTEGER), `achieved_rate_hz` (NUMERIC(7,1)).
- `cal_status` (TEXT), `v_zero`, `i_zero`, `v_cal`, `i_sens` (Calibration parameters).
- `desired_sources`, `applied_sources`, `selector_sources` (JSONB arrays).
- `mismatch_flags` (JSONB array), `timestamp` (TIMESTAMPTZ, Default: `NOW()`).

### 2.3 `user_solar_estimates` (Persistent Solar Accounting)
- `id` (UUID, Primary Key, Default: `gen_random_uuid()`).
- `date` (DATE, NOT NULL, UNIQUE).
- `daily_solar_kwh` (NUMERIC(8,3), NOT NULL, $> 0$).
- `created_by` (UUID, Foreign Key referencing `auth.users.id`).
- `source` (TEXT, Check: `source IN ('user_manual', 'ai_confirmed')`).
- `notes` (TEXT), `created_at`, `updated_at` (TIMESTAMPTZ).

### 2.4 `chat_messages` (SolarMate AI Conversation)
- `id` (UUID, Primary Key, Default: `gen_random_uuid()`).
- `user_id` (UUID, NOT NULL, Foreign Key referencing `auth.users.id`).
- `session_id` (TEXT, NOT NULL, Default: `'default'`).
- `role` (TEXT, Check: `role IN ('user', 'assistant', 'tool')`).
- `content` (TEXT, NOT NULL).
- `tool_name` (TEXT), `tool_call_id` (TEXT).
- `created_at` (TIMESTAMPTZ, Default: `NOW()`).

---

## 3. User Authentication & Administrative State Machine

The platform implements a strict **Zero-Trust Administrative Approval State Machine**:

```
┌────────────────────────────────────────────────────────────────────────────────────────────────────────┐
│                                 USER LIFECYCLE & RBAC STATE MACHINE                                    │
├────────────────────────────────────────────────────────────────────────────────────────────────────────┤
│ 1. User Registration (POST /auth/signup):                                                              │
│    • Supabase Auth creates user in auth.users.                                                         │
│    • Bootstrap Check: If profiles table is EMPTY, first user bootstraps as:                            │
│      role = 'admin', status = 'approved' (First-User Bootstrap Rule).                                  │
│    • Subsequent Users: Created with role = 'user', status = 'pending'.                                 │
│                                                                                                        │
│ 2. Login & Route Guarding (POST /auth/login):                                                          │
│    • Authenticates email and password against Supabase Auth.                                           │
│    • Evaluates profile status:                                                                         │
│      - status == 'approved' -> Issues JWT access token; grants full dashboard access.                  │
│      - status == 'pending'  -> HTTP 403 Forbidden ("Your account is pending administrator approval").  │
│      - status == 'rejected' -> HTTP 403 Forbidden ("Account access has been rejected").                │
│                                                                                                        │
│ 3. Administrator Console (GET /admin/users & POST /admin/users/{id}/approve):                         │
│    • Strict Role Check: Middleware verifies caller has role == 'admin'.                                │
│    • Admin can review user metadata, approve accounts, or reject unauthorized access.                  │
└────────────────────────────────────────────────────────────────────────────────────────────────────────┘
```

- **Pytest Artifacts:**
  - `backend/tests/test_auth_and_admin.py::test_signup_creates_pending_user` $\rightarrow$ Passed.
  - `backend/tests/test_auth_and_admin.py::test_login_pending_user_is_blocked_with_403` $\rightarrow$ Passed.
  - `backend/tests/test_auth_and_admin.py::test_admin_can_approve_pending_user` $\rightarrow$ Passed.

---

## 4. Row Level Security (RLS) & Chat Isolation Audit

To prevent multi-tenant data leakage:
1. **Chat Session Isolation:**
   - Database queries filtering `chat_messages` strictly scope on authenticated `user_id`.
   - Verified via test case: `test_chat_history_per_user_isolation` (User A cannot access or delete User B's conversational logs).
2. **Service Role Security Model:**
   - The backend communicates with Supabase using the backend-only `SUPABASE_SERVICE_ROLE_KEY`.
   - The key is securely loaded from environment variables and is **strictly prohibited from frontend client bundles** (`[VERIFIED]`).

---

## 5. Verification Gate Summary: Database & Security

| Checkpoint | Requirement | Verified Reality | Status | Evidence Source |
|---|---|---|:---:|---|
| **Schema Integrity** | 10 relational tables created with strict constraints | All 10 schemas match SQL migration definitions | `[VERIFIED]` | `migration_*.sql` |
| **First-User Bootstrap** | First user automatically assigned admin status | Bootstrap logic verified in `auth_service.py` | `[VERIFIED]` | `test_auth_and_admin.py` |
| **Pending User Block** | Unapproved users blocked with HTTP 403 | Block verified across login and profile endpoints | `[VERIFIED]` | `test_auth_and_admin.py` |
| **Admin Route Guard** | Admin endpoints reject non-admin tokens with 403 | Admin authorization guard verified | `[VERIFIED]` | `test_auth_and_admin.py` |
| **Per-User Chat Isolation**| Chat history strictly isolated by user_id | Multi-user isolation test verified | `[VERIFIED]` | `test_auth_and_admin.py` |
