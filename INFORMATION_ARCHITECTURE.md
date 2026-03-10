# Pluang CS Operations - Information Architecture Map

**Generated**: 2026-02-24
**Systems Audited**: Salesforce (plg-prod), Jira Cloud (pgb-jira), BigQuery (bem---beli-emas-murni)
**Purpose**: Foundation for CS operations dashboard design

---

## 1. Object Inventory

### 1.1 Salesforce Objects

#### Case Management (Core)

| Object | Records | Date Range | Status |
|--------|--------:|------------|--------|
| **Case** | 439,208 | 2022-08-04 to 2026-02-24 | PRIMARY - active, well-populated |
| CaseComment | 48,121 | 2022-08-04 to 2026-02-24 | Active |
| CaseMilestone | 387,937 | 2022-08-04 to 2025-11-12 | Historical only (stopped Nov 2025) |
| Case_Owner_History__c | 3,023,513 | 2022-08-04 to 2026-02-24 | Active, high volume |
| Agent_Response_Time__c | 332,649 | 2025-07-01 to 2026-02-24 | Active (started Jul 2025) |
| CaseArticle | 0 | N/A | EMPTY |
| CaseTeamMember | 0 | N/A | EMPTY |
| CaseContactRole | 0 | N/A | EMPTY |

#### Messaging / Chat (Omnichannel)

| Object | Records | Date Range | Status |
|--------|--------:|------------|--------|
| **MessagingSession** | 39,889 | 2025-10-15 to 2026-02-24 | Active (new channel, started Oct 2025) |
| MessagingEndUser | 38,694 | 2025-09-30 to 2026-02-24 | Active |
| **LiveChatTranscript** | 31,281 | 2022-09-01 to 2026-02-24 | Active (legacy + current) |
| LiveChatTranscriptEvent | 165,784 | 2022-09-01 to 2026-02-24 | Active |
| LiveChatVisitor | 31,333 | 2022-08-10 to 2026-02-24 | Active |
| LiveAgentSession | 5,211 | 2022-08-10 to 2026-02-24 | Active |
| **Live_Chat_Message__c** | 1,623,330 | 2022-11-14 to 2025-12-31 | Historical only (stopped Dec 2025) |
| **Conversation** | 38,694 | 2025-09-30 to 2026-02-24 | Active (Messaging API, started Sep 2025) |
| **ConversationEntry** | 1,043,003 | 2025-09-30 to 2026-02-16 | Active, high volume |
| ConversationParticipant | 168,980 | 2025-09-30 to 2026-02-24 | Active |
| VoiceCall | 0 | N/A | EMPTY (no voice channel) |

**Key Insight**: There was a migration from LiveChat to Messaging/Conversation API around Sep-Oct 2025. `Live_Chat_Message__c` stopped receiving data Dec 2025. New data flows into `Conversation` + `ConversationEntry`.

#### Knowledge Base

| Object | Records | Date Range | Status |
|--------|--------:|------------|--------|
| **KnowledgeArticle** | 1,821 | 2022-02-25 to 2026-02-19 | Active |
| **Knowledge__kav** | 1,840 | 2022-02-25 to 2026-02-19 | Active (versioned articles) |
| KnowledgeArticleViewStat | 8,385 | N/A (no CreatedDate) | Active (view stats) |
| LinkedArticle | 0 | N/A | EMPTY |
| **Article_FAQ_Activity__c** | 1,951 | 2025-10-15 to 2026-02-19 | Active (Help Center tracking) |
| FAQ_Activity_Line_Item__c | 46,816 | 2025-10-29 to 2026-02-24 | Active (granular activity) |
| Article_Sub_Data_Category__c | 1,526 | 2025-10-15 to 2026-02-19 | Active |
| Data_Category__c | 18 | 2025-09-29 to 2026-01-23 | Reference data |
| Sub_Data_Category__c | 121 | 2025-09-29 to 2026-01-23 | Reference data |
| **GuestArticleVote__c** | 21,913 | 2022-07-30 to 2026-02-24 | Active (Help Center votes) |

#### Surveys & Feedback

| Object | Records | Date Range | Status |
|--------|--------:|------------|--------|
| **SurveyQuestionResponse__c** | 21,515 | 2022-08-04 to 2026-02-24 | Active (custom survey responses) |
| **SurveyTaker__c** | 13,967 | 2022-08-04 to 2026-02-24 | Active (custom survey takers) |
| **User_Feedback__c** | 2,207 | 2025-11-03 to 2026-02-24 | Active (newer feedback system) |
| Survey (standard) | 2 | 2022-07-18 | Dormant |
| SurveyInvitation (standard) | 0 | N/A | EMPTY |
| SurveyResponse (standard) | 0 | N/A | EMPTY |
| SurveyQuestionResponse (standard) | 0 | N/A | EMPTY |
| Survey__c | 1 | 2022-07-18 | Dormant |
| Survey_Question__c | 2 | 2022-07-18 | Dormant |
| QA_Assessment__c | 23,685 | 2022-08-16 to 2024-11-14 | Historical only (stopped Nov 2024) |

**Key Insight**: Standard SF Survey objects are unused. Custom objects (`SurveyQuestionResponse__c`, `SurveyTaker__c`) carry the actual CSAT/survey data. `QA_Assessment__c` is historical (stopped Nov 2024). `User_Feedback__c` is the newer feedback mechanism.

#### Email & Communication

| Object | Records | Date Range | Status |
|--------|--------:|------------|--------|
| **EmailMessage** | 1,026,968 | 2022-08-04 to 2026-02-24 | Active, very high volume |
| JIRA_Comments__c | 0 | N/A | EMPTY |

#### Bot / Automation

| Object | Records | Date Range | Status |
|--------|--------:|------------|--------|
| BotDefinition | 2 | 2024-07-05 to 2025-09-25 | 2 bots defined |
| BotVersion | 2 | 2024-07-05 to 2025-09-25 | Versioned bot configs |

#### Community / Experience Cloud

| Object | Records | Date Range | Status |
|--------|--------:|------------|--------|
| Network | 6 | 2022-07-19 to 2026-02-06 | 6 Experience Cloud sites |
| NetworkMember | 120 | 2022-07-19 to 2026-02-06 | Members |

#### External Channels & Misc

| Object | Records | Date Range | Status |
|--------|--------:|------------|--------|
| **User_Queries__c** | 68,912 | 2025-10-15 to 2026-02-24 | Active (Help Center search queries) |
| **PlayStore_Review__c** | 17,385 | 2022-11-11 to 2026-01-15 | Active (Google Play reviews) |
| Error_Log__c | 21 | 2025-11-27 to 2026-02-24 | Minimal data |
| **Contact** | 177,366 | 2022-08-04 to 2026-02-24 | Active (customer records) |
| Account | 12 | 2022-02-25 to 2022-07-20 | Minimal (person accounts not used) |
| User | 118 | 2022-02-25 to 2026-02-06 | SF internal users/agents |

---

### 1.2 Jira Projects

#### CSE - Customer Service Escalations (Project ID: 11301)

| Attribute | Value |
|-----------|-------|
| **Estimated Issues** | 66,385+ (based on latest key CSE-66385) |
| **Issue Types** | Task, Sub-task, Story, Epic |
| **Status Categories** | To Do, In Progress, Done (all active) |
| **Key Statuses** | MOTHER JIRA (To Do), Development (In Progress), Resolved (Done) |
| **Creator Pattern** | `jira.integration@pluang.com` (automated from SF) |
| **Priority Levels** | Normal, Important |

**Custom Fields Observed** (non-null on sample issues):
- `customfield_10380`: SLA/urgency classification (e.g., "Normal: 3-10 working days")
- `customfield_10480`: Yes/No field (observed "No")
- `customfield_10452`: Rich text - design brief template (appears to be a project-wide template, not per-issue data)
- Standard: `parent`, `assignee`, `reporter`, `priority`, `labels`, `components`

**CSE Issue Structure**:
- Mother JIRA tasks act as category containers (e.g., "Crypto Transfer Received Issue (WRONG DETAILS)")
- Sub-tasks are individual escalations with structured descriptions containing:
  - User ID, Name
  - Transaction details (asset, quantity, network, wallet addresses, hashes)
  - Case summary (aging, pain point, urgency)
  - **SF ID** references (e.g., "SF ID: 00439512 (L2), 00439307 (L1)")
  - Error type classification
  - Analysis notes

#### CTI - Customer Tech Issue (Project ID: 12028)

| Attribute | Value |
|-----------|-------|
| **Estimated Issues** | 1,353+ (based on latest key CTI-1353) |
| **Issue Types** | Task, Sub-task |
| **Status Categories** | To Do, In Progress, Done (all active) |
| **Key Statuses** | Mother Jira (To Do), In Progress, Done |
| **Priority Levels** | Normal, Important |

**CTI Issue Structure**:
- Mother JIRA tasks categorize tech issues (e.g., "Platform / Apps Issue")
- Sub-tasks are individual tech escalations with:
  - User ID, Name
  - Summary (pain point, urgency)
  - **SF ID** references (e.g., "SF ID: 00438783 (Email)")
  - Screenshots attached
  - Cross-project links (CTI-1350 `relates to` CSE-66330)

---

### 1.3 BigQuery

**Project**: `bem---beli-emas-murni`
**Status**: BLOCKED - No valid credentials available from this environment

**Known tables** (from prior user sessions via browser console):
- `user_to_salesforce_crm_identifier_mappings` - Maps Pluang user IDs to SF Contact/Case IDs

**Action Required**: Run `gcloud auth application-default login --project=bem---beli-emas-murni` to establish credentials, or provide a service account key with BigQuery Data Viewer permissions on this project.

---

## 2. Entity Relationship Map

### 2.1 Salesforce Internal Relationships

```
Contact (177K)
  ├── Case (439K) ───── [ContactId -> Contact.Id]
  │     ├── CaseComment (48K) ───── [ParentId -> Case.Id]
  │     ├── CaseMilestone (388K) ───── [CaseId -> Case.Id] (historical, stopped Nov 2025)
  │     ├── Case_Owner_History__c (3M) ───── [Case__c -> Case.Id]
  │     ├── Agent_Response_Time__c (333K) ───── [Case__c -> Case.Id] (started Jul 2025)
  │     ├── EmailMessage (1M) ───── [ParentId -> Case.Id]
  │     ├── LiveChatTranscript (31K) ───── [CaseId -> Case.Id]
  │     │     └── LiveChatTranscriptEvent (166K)
  │     ├── MessagingSession (40K) ───── [CaseId -> Case.Id]
  │     └── JIRA_Key__c field ───── [text link to Jira issue key]
  │
  ├── SurveyTaker__c (14K) ───── [likely Contact__c -> Contact.Id]
  │     └── SurveyQuestionResponse__c (22K)
  │
  └── User_Feedback__c (2.2K) ───── [likely Contact__c -> Contact.Id]

Knowledge__kav (1.8K)
  ├── Article_FAQ_Activity__c (2K)
  │     └── FAQ_Activity_Line_Item__c (47K)
  ├── Article_Sub_Data_Category__c (1.5K)
  ├── GuestArticleVote__c (22K)
  └── KnowledgeArticleViewStat (8.4K)

Conversation (39K)
  ├── ConversationEntry (1M)
  └── ConversationParticipant (169K)

User_Queries__c (69K) ───── [standalone, Help Center search logs]
PlayStore_Review__c (17K) ───── [standalone, Google Play Store]
```

### 2.2 Salesforce <-> Jira Linkage

```
SF Case ─── JIRA_Key__c ──────────> Jira CSE/CTI Issue Key
           (text field, 7.9%        (e.g., "CSE-12345")
            of cases populated)

Jira Issue ─── description ────────> SF CaseNumber
               (unstructured,        (e.g., "SF ID: 00439512")
                regex-extractable)
```

**Linkage Characteristics**:
- **SF -> Jira**: `JIRA_Key__c` field on Case. Only 7.9% populated (escalated cases).
- **Jira -> SF**: SF CaseNumber embedded in Jira issue description text. Pattern: `SF ID: NNNNNNN` or `Salesforce ticket number is NNNNNNN`. Not a structured field - requires text parsing.
- **Jira creator**: `jira.integration@pluang.com` - CSE issues are auto-created from SF via integration.
- **Cross-project**: CTI issues can link to CSE issues via `issuelinks` (relates to).

### 2.3 Salesforce <-> BigQuery Linkage (Inferred)

```
SF Contact.Id ──────> BQ user_to_salesforce_crm_identifier_mappings
                      (maps Pluang userId <-> SF ContactId)

SF Case.CaseNumber ──> BQ (unknown - needs exploration)
```

**Action Required**: Once BQ credentials are established, query the mapping table schema and identify all join keys.

---

## 3. Data Availability Matrix

### 3.1 Dashboard Data Needs vs Available Sources

| Data Need | Salesforce | Jira | BigQuery |
|-----------|:----------:|:----:|:--------:|
| **Ticket Volume & Trends** | Case (439K) | - | - |
| **Channel Mix** | Case.Origin | - | - |
| **Category Breakdown** | Ticket_Category__c (98.5%) | - | - |
| **Sub-Category Drill-down** | Sub_Category__c (98.5%) | - | - |
| **Granular Issue Type** | Items__c (98.5%) | - | - |
| **SLA Breach Rate** | SLA_Breached__c (100%) | - | - |
| **First Response Time** | X1st_agent_response_time__c (62%) | - | - |
| **Ticket Aging** | Ticket_Aging__c (100%) | - | - |
| **Agent Aging** | Agent_Aging__c (100%) | - | - |
| **Reopen Rate** | Ticket_Reopen__c (100%, 0.3%) | - | - |
| **Agent Assignment History** | Case_Owner_History__c (3M) | - | - |
| **Agent Response Times** | Agent_Response_Time__c (333K) | - | - |
| **Email Conversations** | EmailMessage (1M) | - | - |
| **Chat Transcripts (legacy)** | LiveChatTranscript (31K), Live_Chat_Message__c (1.6M) | - | - |
| **Chat Transcripts (current)** | Conversation (39K), ConversationEntry (1M) | - | - |
| **Escalation Tracking** | JIRA_Key__c (7.9%) | CSE (66K+), CTI (1.3K+) | - |
| **Escalation Resolution** | - | Status workflows | - |
| **KB Article Performance** | Article_FAQ_Activity__c (2K), GuestArticleVote__c (22K) | - | - |
| **Help Center Search** | User_Queries__c (69K) | - | - |
| **CSAT / Survey** | SurveyQuestionResponse__c (22K), User_Feedback__c (2.2K) | - | - |
| **QA Scores** | QA_Assessment__c (24K, stopped Nov 2024) | - | - |
| **Play Store Reviews** | PlayStore_Review__c (17K) | - | - |
| **Customer Identity** | Contact (177K) | - | user_to_salesforce_crm_identifier_mappings |
| **Bot Containment** | BotDefinition (2) | - | - |
| **Bot Conversations** | Bot_Transcript__c (EMPTY) | - | Possibly |
| **User Product Data** | - | - | Yes (needs exploration) |

### 3.2 Case Field Usability (Last 90 Days: 44,890 cases)

| Field | Population | Avg Value | Dashboard Use |
|-------|:----------:|-----------|:-------------:|
| Ticket_Category__c | 98.5% | 15 values | PRIMARY filter |
| Sub_Category__c | 98.5% | 40+ values | Drill-down filter |
| Items__c | 98.5% | Many values | Granular filter |
| SLA_Breached__c | 100% | 3.4% true | KPI card |
| Ticket_Reopen__c | 100% | 0.3% true | KPI card |
| Ticket_Aging__c | 97% >0 | ~7.4 days | KPI / trend |
| Agent_Aging__c | 77% >0 | ~5.2 days | KPI / trend |
| X1st_agent_response_time__c | 62% | ~57 min | KPI (filter to agent-handled) |
| Issue_Category__c | 8.7% | 8 values | NOT reliable |
| JIRA_Key__c | 7.9% | Text | Escalation link only |
| Auto_Closed__c | 0.05% true | - | BROKEN |
| Bot_Transcript__c | 0% | - | DEAD |

### 3.3 Case Origins (Channel Mix)

Key Origins: Email, EmailCase, In-App, Phone, Live Chat, Live Chatbot Case, L1 Agent, Play Store, Instagram, Help Center

---

## 4. Cross-System Join Keys

| From | To | Join Key | Coverage | Type |
|------|----|----------|:--------:|------|
| SF Case | SF Contact | `Case.ContactId` = `Contact.Id` | ~100% | Lookup |
| SF Case | SF EmailMessage | `EmailMessage.ParentId` = `Case.Id` | Per case | Parent-child |
| SF Case | SF LiveChatTranscript | `LiveChatTranscript.CaseId` = `Case.Id` | Per case | Lookup |
| SF Case | SF MessagingSession | `MessagingSession.CaseId` = `Case.Id` | Per case | Lookup |
| SF Case | SF Case_Owner_History__c | `Case_Owner_History__c.Case__c` = `Case.Id` | Per case | Custom lookup |
| SF Case | SF Agent_Response_Time__c | `Agent_Response_Time__c.Case__c` = `Case.Id` | Per case | Custom lookup |
| SF Case | Jira CSE/CTI | `Case.JIRA_Key__c` = Jira issue key | 7.9% | Text match |
| Jira CSE/CTI | SF Case | Jira `description` contains SF `CaseNumber` | ~100% of Jira issues | Text parse (regex) |
| Jira CTI | Jira CSE | `issuelinks` (relates to) | Some | Structured link |
| SF Contact | BQ User Mapping | `Contact.Id` = BQ mapping table | Unknown | Needs exploration |
| BQ User Mapping | Pluang userId | BQ mapping table | Unknown | Needs exploration |

### 4.1 Recommended Join Strategy

**SF -> Jira (escalation funnel)**:
```sql
-- From SF side
SELECT JIRA_Key__c FROM Case WHERE JIRA_Key__c != null
-- Then query Jira by key
```

**Jira -> SF (resolution tracking)**:
```
-- Parse SF CaseNumber from Jira description
-- Regex: /SF ID:\s*(\d{8})/  or  /Salesforce ticket number is (\d{8})/
-- Then query SF: SELECT Id FROM Case WHERE CaseNumber = 'NNNNNNNN'
```

**SF -> BQ (customer context)**:
```
-- Once BQ credentials available:
-- SF Contact.Id -> BQ user_to_salesforce_crm_identifier_mappings -> Pluang userId
-- Then join to any BQ user/transaction tables
```

---

## 5. Dead Ends & Data Gaps

### 5.1 Confirmed Dead (Do Not Use)

| Data Point | Object/Field | Issue |
|------------|-------------|-------|
| Bot conversation transcripts | `Bot_Transcript__c` | Field exists but 0% populated across all origins and date ranges |
| Standard SF Surveys | `Survey`, `SurveyInvitation`, `SurveyResponse`, `SurveyQuestionResponse` | All empty or dormant (2 surveys from 2022, no responses) |
| Auto-closure tracking | `Auto_Closed__c` | 100% populated but only 24 cases true in 90 days (0.05%) |
| Case-Article links | `CaseArticle` | 0 records |
| Case team tracking | `CaseTeamMember` | 0 records |
| Voice channel | `VoiceCall` | 0 records |
| Jira Comments sync | `JIRA_Comments__c` | 0 records |
| Linked Articles | `LinkedArticle` | 0 records |

### 5.2 Partially Available (Use With Caveats)

| Data Point | Object/Field | Issue | Workaround |
|------------|-------------|-------|------------|
| First Response Time | `X1st_agent_response_time__c` | 43% null, some negative values | Filter to agent-handled cases (Origin != bot/auto) |
| Issue Category | `Issue_Category__c` | 91.3% null | Use `Ticket_Category__c` instead |
| Jira escalation link | `JIRA_Key__c` | 7.9% populated | Only useful for escalation funnel, not general analysis |
| QA Scores | `QA_Assessment__c` | Stopped Nov 2024 | Historical analysis only; find replacement QA system |
| CaseMilestone | `CaseMilestone` | Stopped Nov 2025 | Historical SLA tracking; replaced by `SLA_Breached__c` boolean |
| Legacy chat messages | `Live_Chat_Message__c` | Stopped Dec 2025 | Use for historical; `ConversationEntry` for current |

### 5.3 Not Yet Accessible

| Data Point | System | Blocker |
|------------|--------|---------|
| User product/transaction data | BigQuery | No credentials configured |
| User-to-SF mapping table schema | BigQuery | No credentials configured |
| Bot containment rate | Unknown | `Bot_Transcript__c` empty; bot definition exists but conversation data doesn't flow to SF |
| Help Center page view analytics | Unknown | Not in SF; may be in GA/BQ |
| Agent utilization / concurrent chats | Unknown | `LiveAgentSession` has 5.2K records but limited data |

---

## 6. Recommendations

### 6.1 Immediate (Dashboard MVP)

1. **Primary data source: Salesforce Case object**. With 439K records, 98.5% category coverage, and built-in timing/SLA fields, this is dashboard-ready. No ETL needed.

2. **3-tier category drill-down**: `Ticket_Category__c` (15 values) -> `Sub_Category__c` (40+ values) -> `Items__c` (granular). All at 98.5% fill rate.

3. **Timing KPIs directly from Case**:
   - FRT: `X1st_agent_response_time__c` (filter to Origin != 'Live Chatbot Case', 'Help Center')
   - Resolution time: `Ticket_Aging__c` (minutes, convert to hours/days)
   - Agent handle time: `Agent_Aging__c` (minutes)
   - SLA: `SLA_Breached__c` (boolean, 3.4% breach rate)

4. **Exclude spam from operational metrics**: 21.6% of Sub_Category is "Spam". Apply `Sub_Category__c != 'Spam'` filter for meaningful ops metrics.

5. **Chat data migration**: Use `Conversation` + `ConversationEntry` for current data (Oct 2025+). Use `LiveChatTranscript` + `Live_Chat_Message__c` for historical (pre-Dec 2025).

### 6.2 Near-Term (Cross-System Integration)

6. **Escalation funnel**: Build SF -> Jira pipeline using `JIRA_Key__c`. Only 7.9% of cases escalate - track escalation rate by category, measure Jira resolution time, and join back to SF for end-to-end metrics.

7. **BigQuery credentials**: Priority action - run `gcloud auth application-default login` to unlock user/transaction data. The `user_to_salesforce_crm_identifier_mappings` table is the bridge between product data and CS data.

8. **Help Center analytics**: `User_Queries__c` (69K records since Oct 2025) + `Article_FAQ_Activity__c` + `GuestArticleVote__c` together form a complete Help Center performance picture: what users search -> what articles they find -> whether they vote helpful.

### 6.3 Engineering Required

9. **Bot containment rate**: `Bot_Transcript__c` is empty. Need engineering to either populate this field or create a new data pipeline from the bot platform (2 bots defined in `BotDefinition`) to track containment vs. escalation to agent.

10. **QA replacement**: `QA_Assessment__c` stopped in Nov 2024 (24K historical records). Identify the current QA tool and create a data feed.

11. **Structured Jira-SF linking**: Current link is unstructured text in Jira descriptions. Consider adding a custom field in Jira (SF Case Number) populated by the `jira.integration` automation to enable clean bidirectional queries.

12. **Auto-close tracking**: `Auto_Closed__c` is broken (0.05%). If auto-closure is a real workflow, the flag logic needs fixing. If not, remove from dashboards.

---

## Appendix A: Salesforce Object Audit Raw Data

| Object | Count | Min Date | Max Date |
|--------|------:|----------|----------|
| Case | 439,208 | 2022-08-04 | 2026-02-24 |
| CaseComment | 48,121 | 2022-08-04 | 2026-02-24 |
| CaseArticle | 0 | N/A | N/A |
| CaseMilestone | 387,937 | 2022-08-04 | 2025-11-12 |
| CaseTeamMember | 0 | N/A | N/A |
| CaseContactRole | 0 | N/A | N/A |
| Case_Owner_History__c | 3,023,513 | 2022-08-04 | 2026-02-24 |
| Agent_Response_Time__c | 332,649 | 2025-07-01 | 2026-02-24 |
| MessagingSession | 39,889 | 2025-10-15 | 2026-02-24 |
| MessagingEndUser | 38,694 | 2025-09-30 | 2026-02-24 |
| LiveChatTranscript | 31,281 | 2022-09-01 | 2026-02-24 |
| LiveChatTranscriptEvent | 165,784 | 2022-09-01 | 2026-02-24 |
| LiveChatVisitor | 31,333 | 2022-08-10 | 2026-02-24 |
| LiveAgentSession | 5,211 | 2022-08-10 | 2026-02-24 |
| Live_Chat_Message__c | 1,623,330 | 2022-11-14 | 2025-12-31 |
| VoiceCall | 0 | N/A | N/A |
| Conversation | 38,694 | 2025-09-30 | 2026-02-24 |
| ConversationEntry | 1,043,003 | 2025-09-30 | 2026-02-16 |
| ConversationParticipant | 168,980 | 2025-09-30 | 2026-02-24 |
| KnowledgeArticle | 1,821 | 2022-02-25 | 2026-02-19 |
| Knowledge__kav | 1,840 | 2022-02-25 | 2026-02-19 |
| KnowledgeArticleViewStat | 8,385 | N/A | N/A |
| LinkedArticle | 0 | N/A | N/A |
| Data_Category__c | 18 | 2025-09-29 | 2026-01-23 |
| Article_FAQ_Activity__c | 1,951 | 2025-10-15 | 2026-02-19 |
| FAQ_Activity_Line_Item__c | 46,816 | 2025-10-29 | 2026-02-24 |
| Article_Sub_Data_Category__c | 1,526 | 2025-10-15 | 2026-02-19 |
| Sub_Data_Category__c | 121 | 2025-09-29 | 2026-01-23 |
| Survey | 2 | 2022-07-18 | 2022-07-18 |
| SurveyInvitation | 0 | N/A | N/A |
| SurveyResponse | 0 | N/A | N/A |
| SurveyQuestionResponse | 0 | N/A | N/A |
| Survey__c | 1 | 2022-07-18 | 2022-07-18 |
| Survey_Question__c | 2 | 2022-07-18 | 2022-07-18 |
| SurveyQuestionResponse__c | 21,515 | 2022-08-04 | 2026-02-24 |
| SurveyTaker__c | 13,967 | 2022-08-04 | 2026-02-24 |
| User_Feedback__c | 2,207 | 2025-11-03 | 2026-02-24 |
| QA_Assessment__c | 23,685 | 2022-08-16 | 2024-11-14 |
| BotDefinition | 2 | 2024-07-05 | 2025-09-25 |
| BotVersion | 2 | 2024-07-05 | 2025-09-25 |
| Network | 6 | 2022-07-19 | 2026-02-06 |
| NetworkMember | 120 | 2022-07-19 | 2026-02-06 |
| EmailMessage | 1,026,968 | 2022-08-04 | 2026-02-24 |
| JIRA_Comments__c | 0 | N/A | N/A |
| PlayStore_Review__c | 17,385 | 2022-11-11 | 2026-01-15 |
| User_Queries__c | 68,912 | 2025-10-15 | 2026-02-24 |
| Error_Log__c | 21 | 2025-11-27 | 2026-02-24 |
| GuestArticleVote__c | 21,913 | 2022-07-30 | 2026-02-24 |
| Contact | 177,366 | 2022-08-04 | 2026-02-24 |
| Account | 12 | 2022-02-25 | 2022-07-20 |
| User | 118 | 2022-02-25 | 2026-02-06 |

## Appendix B: Jira Project Summary

### CSE - Customer Service Escalations
- **Project ID**: 11301
- **URL**: pgb-jira.atlassian.net/projects/CSE
- **Cloud ID**: e390dcc1-1939-4cdf-9524-4b16401cf1df
- **Latest Issue**: CSE-66385 (2026-02-24)
- **Issue Types**: Task, Sub-task, Story, Epic
- **Workflow Statuses**: MOTHER JIRA (To Do) -> Development (In Progress) -> Resolved (Done)
- **Integration**: Auto-created by `jira.integration@pluang.com` from Salesforce
- **SF Link Pattern**: Description contains "SF ID: NNNNNNNN" with L1/L2 level indicators

### CTI - Customer Tech Issue
- **Project ID**: 12028
- **URL**: pgb-jira.atlassian.net/projects/CTI
- **Cloud ID**: e390dcc1-1939-4cdf-9524-4b16401cf1df
- **Latest Issue**: CTI-1353 (2026-02-24)
- **Issue Types**: Task, Sub-task
- **Workflow Statuses**: Mother Jira (To Do) -> In Progress -> Done
- **Integration**: Manually created by CS agents, linked to CSE via `issuelinks`
- **SF Link Pattern**: Description contains "SF ID: NNNNNNNN"

## Appendix C: BigQuery (Pending)

**Project**: `bem---beli-emas-murni`
**Status**: Credentials not configured
**Known Table**: `user_to_salesforce_crm_identifier_mappings`
**Setup Command**: `gcloud auth application-default login --project=bem---beli-emas-murni`
