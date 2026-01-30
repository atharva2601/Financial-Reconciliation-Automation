# Financial Reconciliation Automation (MCP)

A production-style financial reconciliation system built using a
multi-agent architecture and the Model Context Protocol (MCP).

The system reconciles ERP, bank, and spreadsheet data using
deterministic rules first, with optional LLM escalation for edge cases.

---

## Overview

I built a financial reconciliation pipeline where AI agents interact
with ERP data, bank feeds, and spreadsheets through a single,
schema-validated MCP interface.

A Planner agent turns a finance request into a DAG.
A SQL Analyst pulls ERP and bank data using parameterized, paged queries.
A Validator reconciles transactions using deterministic rules and only
uses an LLM for ambiguous edge cases.
A Communicator produces a finance-friendly report.

The system is fast, auditable, and extensible to new data sources.

---

## Flow

### 1. Inputs
Finance provides a date window, entity, tolerance thresholds, and
recipients. These are normalized into a single Request object.

### 2. Planning
The Planner validates scope, checks MCP tool availability, and emits a
DAG:
- ERP pull
- Bank pull
- Optional Excel adjustments
- Validation
- Communication

A unique run_id is generated for full auditability.

### 3. Extraction
The SQL Analyst queries Postgres via the MCP DB adapter using versioned
SQL templates with bound parameters. Results are paged, normalized, and
schema-validated.

### 4. Validation
The Validator applies a strict-to-fuzzy ladder:
- Exact ID + amount
- Amount + date proximity
- Fuzzy counterparty + amount

Tolerance gates (absolute and percentage) determine acceptance.
Ambiguous cases may be escalated to an LLM via MCP with redaction and
confidence gating.

### 5. Reporting
Results are summarized and delivered via the MCP email adapter.
Idempotency keys ensure retries never duplicate emails.

---

## Architecture Principles

- Rules-first, LLM-optional
- Fully auditable decisions
- Safe, parameterized data access
- MCP-based tool abstraction
- Plug-and-play future integrations

---

## Public Repo Note

Infrastructure files and real environment variables are intentionally
excluded. This repository focuses on architecture, MCP contracts, and
reconciliation logic.
