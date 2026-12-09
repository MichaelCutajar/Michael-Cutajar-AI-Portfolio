-- Sanitised structural overview of Wallet Hunter's 9-table SQLite WAL schema
-- Inspected via source-only DDL audit (July 2026 DB+WAL row counts noted in comments).
-- Note: Application-level logical links & indexes are used; SQL FOREIGN KEY constraints
-- were not declared in the archived DDL. Raw wallet addresses & trades are excluded.

PRAGMA journal_mode = WAL;

CREATE TABLE wallets (
    address TEXT PRIMARY KEY,          -- 390,553 rows (July WAL recount)
    discovery_source TEXT,
    activity_count INTEGER
);

CREATE TABLE trades (
    trade_key TEXT PRIMARY KEY,        -- 6,139,322 rows (July WAL recount)
    wallet TEXT NOT NULL,              -- logical link -> wallets.address
    condition_id TEXT,
    asset TEXT,
    side TEXT,
    price REAL,
    size REAL,
    ts INTEGER
);
-- M13 deterministic key: tx_id | lower(wallet) | asset | UPPER(side) | int(ts)
-- Duplicate IntegrityError returns early before incrementing wallet counters.

CREATE TABLE scores (
    address TEXT PRIMARY KEY,          -- 141,750 rows
    score REAL,
    shadow_clv REAL,
    shadow_slippage REAL
);

CREATE TABLE filtered_wallets (
    address TEXT PRIMARY KEY,          -- 7,927 rows
    disposition TEXT
);

CREATE TABLE orderbook_snapshots (
    snapshot_id TEXT PRIMARY KEY,      -- 198,842 rows
    asset TEXT,
    captured_at INTEGER
);

CREATE TABLE clv_observations (
    trade_key TEXT,                    -- 213,137 rows
    horizon_seconds INTEGER,
    clv_raw REAL,                      -- normalised price diff (x100 for cents)
    PRIMARY KEY (trade_key, horizon_seconds)
);

CREATE TABLE shadow_trades (
    shadow_id TEXT PRIMARY KEY,        -- 70,106 rows
    leader_trade_key TEXT,
    wallet TEXT,
    status TEXT
);

CREATE TABLE consensus_signals (
    signal_id TEXT PRIMARY KEY,        -- 23,964 rows
    condition_id TEXT,
    state TEXT
);

CREATE TABLE consensus_votes (
    vote_id TEXT PRIMARY KEY,          -- 66,696 rows
    signal_id TEXT
);
