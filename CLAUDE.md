# Pluang Salesforce Data Audit

## Connection
- SF org alias: `plg-prod`
- CLI path: `/usr/local/bin/sf` (must set PATH="/usr/local/bin:$PATH" before use)
- Always use: `sf data query --target-org plg-prod --result-format json`
- For large datasets (>2000 rows): add `--all-rows` flag and use `--result-format csv`

## Key Facts
- **Total cases (last 90 days, as of 2026-02-18): 44,890**
- Case object has ~437K records from Aug 2022 to present
- Key Origins: Email, EmailCase, In-App, Phone, Live Chat, Live Chatbot Case, L1 Agent, Play Store, Instagram, Help Center

---

## 1. Category Fields (Last 90 Days)

### Ticket_Category__c — WELL POPULATED (98.5%)
Null/empty: 658 cases (1.5%)

| Value | Count | % |
|-------|------:|---:|
| Other Issues (General) | 11,729 | 26.1% |
| Application | 11,133 | 24.8% |
| Account Management | 7,580 | 16.9% |
| Top up | 4,251 | 9.5% |
| Onboarding | 2,531 | 5.6% |
| Asset Crypto | 1,204 | 2.7% |
| Asset US Stocks | 1,195 | 2.7% |
| Cashout | 1,107 | 2.5% |
| Asset Gold | 1,007 | 2.2% |
| Indonesian Stocks | 902 | 2.0% |

Other categories: Security & Fraud (473), Asset Mutual Fund (316), Asset Crypto Futures (266), Marketing Program (221)

### Sub_Category__c — WELL POPULATED (98.5%)
Null/empty: 661 cases (1.5%)

| Value | Count | % |
|-------|------:|---:|
| Spam | 9,714 | 21.6% |
| New Device Verification | 8,713 | 19.4% |
| Change Phone Number | 2,937 | 6.5% |
| Direct BCA Refund | 2,106 | 4.7% |
| Pluang Account Activation/Deactivation | 1,622 | 3.6% |
| Basic Verification | 1,484 | 3.3% |
| Features & Suggestions | 1,253 | 2.8% |
| Change User Name | 1,084 | 2.4% |
| Login | 970 | 2.2% |
| Direct BCA Ops Checking | 746 | 1.7% |

Other notable: PIN (682), Reports (644), Change/Delete Bank Account (603), Bank Verification (568)

### Issue_Category__c — MOSTLY EMPTY (91.3% null)
Null/empty: 40,973 cases (91.3%)

| Value | Count | % of total |
|-------|------:|---:|
| General Issue | 2,097 | 4.7% |
| Application Issue | 748 | 1.7% |
| Onboarding and Verification Issue | 426 | 0.9% |
| Top-Up Issue Resolution | 221 | 0.5% |
| Transaction Issue | 202 | 0.4% |
| Fraud and Suspicion Issue | 104 | 0.2% |
| Portfolio Issue | 74 | 0.2% |
| Cashout Issue Resolution | 45 | 0.1% |

**Note**: Only 3,917 cases (8.7%) have this populated. Likely a newer or optional field — NOT reliable for dashboard use.

### Items__c — WELL POPULATED (98.5%)
Null/empty: 683 cases (1.5%)

| Value | Count | % |
|-------|------:|---:|
| Face Verification Failed | 7,299 | 16.3% |
| Unclassified | 6,463 | 14.4% |
| Spam Email | 2,169 | 4.8% |
| Change Phone Number - Registered Number Inactive | 1,429 | 3.2% |
| BCA Name Not Unique | 1,296 | 2.9% |
| Wrong Input | 1,042 | 2.3% |
| Duplicate Ticket | 992 | 2.2% |
| App Login Issue | 931 | 2.1% |
| Pluang Account Deactivation | 890 | 2.0% |
| NIK Already Registered | 756 | 1.7% |

Other notable: New Device Manual Verification (748), Pluang Account Activation (731), Change Phone Number - New Number Already Registered (682), New Device Verification General (666)

---

## 2. Operational Flag Fields (Last 90 Days)

### SLA_Breached__c — FULLY POPULATED (boolean)
| Value | Count | % |
|-------|------:|---:|
| false | 43,343 | 96.6% |
| true | 1,547 | 3.4% |

**Dashboard-ready.** ~3.4% SLA breach rate.

### Auto_Closed__c — FULLY POPULATED but nearly all false
| Value | Count | % |
|-------|------:|---:|
| false | 44,866 | 99.9% |
| true | 24 | 0.05% |

**Effectively unused.** Only 24 cases auto-closed in 90 days. May not be a reliable metric.

### Reopen_Count__c — FULLY POPULATED (numeric, all 44,890 non-null)
- Avg: 0.004 (very low)
- Min: 0, Max: 4
- Cannot be grouped in SOQL (formula or number field)

**Very few reopens** — most cases are 0. Cross-reference with Ticket_Reopen__c.

### Ticket_Reopen__c — FULLY POPULATED (boolean)
| Value | Count | % |
|-------|------:|---:|
| false | 44,738 | 99.7% |
| true | 152 | 0.3% |

**Dashboard-ready** but very low reopen rate (0.3%).

---

## 3. Timing / Aging Fields (Last 90 Days)

Values appear to be in **minutes**.

### X1st_agent_response_time__c (First Response Time)
- Populated (non-null): 27,940 / 44,890 (62.2%)
- Populated (> 0): 25,522 / 44,890 (56.9%)
- **Avg FRT (where > 0): 56.8 minutes (~0.95 hours)**
- Note: Some negative values exist (data quality issue — likely formula/timezone quirk)

**Usable for dashboard** but ~43% of cases have no FRT (likely auto-resolved, spam, or bot-only cases).

### Ticket_Aging__c
- Populated (non-null): 44,890 / 44,890 (100%)
- Populated (> 0): 43,380 / 44,890 (96.6%)
- **Avg Ticket Aging (where > 0): 10,668 minutes (~7.4 days)**

**Well populated.** Likely a formula field (always calculated). Dashboard-ready.

### Agent_Aging__c
- Populated (non-null): 44,890 / 44,890 (100%)
- Populated (> 0): 34,532 / 44,890 (76.9%)
- **Avg Agent Aging (where > 0): 7,420 minutes (~5.2 days)**

**Well populated.** Dashboard-ready. ~23% have zero agent aging (likely auto-resolved or spam).

---

## 4. Bot_Transcript__c — EMPTY (0%)
- Field type: Long Text Area (cannot be filtered in SOQL WHERE clause)
- Sampled across: Live Chatbot Case, Live Chat, Help Center, In-App, Email origins
- Sampled across: recent (last 90 days) and older (2023) records
- **Result: ALL sampled records returned null**
- **NOT usable.** Field exists but is not being populated by any integration.

---

## 5. JIRA_Key__c — SPARSELY POPULATED (7.9%)
- Non-null: 3,562 / 44,890 (7.9%)
- **Usable for linking escalated cases to JIRA tickets**, but only ~8% of cases are linked.
- Good for escalation tracking dashboards, not for general case analysis.

---

## Field Usability Summary

### Dashboard-Ready (Well Populated)
| Field | Population Rate | Notes |
|-------|:-:|-------|
| Ticket_Category__c | 98.5% | Primary categorization — 15 values |
| Sub_Category__c | 98.5% | Detailed sub-category — 40+ values |
| Items__c | 98.5% | Most granular issue type — many values |
| SLA_Breached__c | 100% | Boolean, 3.4% breach rate |
| Ticket_Reopen__c | 100% | Boolean, 0.3% reopen rate |
| Reopen_Count__c | 100% | Numeric, max 4, avg ~0 |
| Ticket_Aging__c | 100% (97% >0) | Minutes, avg ~7.4 days |
| Agent_Aging__c | 100% (77% >0) | Minutes, avg ~5.2 days |
| X1st_agent_response_time__c | 62% | Minutes, avg ~57 min (has negatives) |

### Sparse / Limited Use
| Field | Population Rate | Notes |
|-------|:-:|-------|
| Issue_Category__c | 8.7% | Mostly null — newer/optional field |
| JIRA_Key__c | 7.9% | Only escalated cases |
| Auto_Closed__c | 100% (but 0.05% true) | Effectively unused |

### Empty / Not Usable
| Field | Population Rate | Notes |
|-------|:-:|-------|
| Bot_Transcript__c | ~0% | Long text area, never populated |

---

## Key Observations for Dashboard Design
1. **3-tier categorization works**: Ticket_Category -> Sub_Category -> Items gives you broad-to-granular drill-down with 98.5% coverage
2. **Issue_Category__c is NOT a replacement** for the above — it's a parallel taxonomy that's barely populated (8.7%)
3. **SLA breach rate is low** (3.4%) — might want to cross-tab by Origin and Ticket_Category
4. **Reopen rate is very low** (0.3%) — either operations are good or reopens aren't being tracked consistently
5. **Auto_Closed__c is essentially broken** — only 24 cases in 90 days, not reflecting actual auto-closure behavior
6. **FRT has a 43% gap** — filter to agent-handled cases for meaningful FRT metrics
7. **Bot_Transcript__c is dead** — if you need chatbot conversation data, it's not flowing into Salesforce
8. **JIRA linking is sparse** — only 8% of cases, but useful for escalation funnel analysis
9. **~21.6% of sub-categories are "Spam"** — consider excluding from operational metrics
10. **Timing fields appear to be in minutes** — convert to hours/days for dashboard display
