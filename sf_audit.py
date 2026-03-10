#!/usr/bin/env python3
"""Salesforce object audit script - counts, date ranges for all relevant objects."""
import subprocess
import json
import sys

OBJECTS = [
    "Case", "CaseComment", "CaseArticle", "CaseMilestone", "CaseTeamMember",
    "CaseContactRole", "Case_Owner_History__c", "Agent_Response_Time__c",
    "MessagingSession", "MessagingEndUser", "LiveChatTranscript",
    "LiveChatTranscriptEvent", "LiveChatVisitor", "LiveAgentSession",
    "Live_Chat_Message__c", "VoiceCall", "Conversation", "ConversationEntry",
    "ConversationParticipant",
    "KnowledgeArticle", "Knowledge__kav", "KnowledgeArticleViewStat",
    "LinkedArticle", "Data_Category__c", "Article_FAQ_Activity__c",
    "FAQ_Activity_Line_Item__c", "Article_Sub_Data_Category__c", "Sub_Data_Category__c",
    "Survey", "SurveyInvitation", "SurveyResponse", "SurveyQuestionResponse",
    "Survey__c", "Survey_Question__c", "SurveyQuestionResponse__c", "SurveyTaker__c",
    "User_Feedback__c", "QA_Assessment__c",
    "BotDefinition", "BotVersion",
    "Network", "NetworkMember",
    "EmailMessage", "JIRA_Comments__c", "PlayStore_Review__c",
    "User_Queries__c", "Error_Log__c", "GuestArticleVote__c",
    "Contact", "Account", "User",
]

def run_soql(query):
    """Run a SOQL query and return parsed JSON result."""
    cmd = ["/usr/local/bin/sf", "data", "query",
           "--query", query,
           "--target-org", "plg-prod",
           "--result-format", "json"]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    # The stdout may contain warning lines before JSON - find JSON start
    stdout = result.stdout
    json_start = stdout.find('{')
    if json_start == -1:
        return None
    try:
        return json.loads(stdout[json_start:])
    except json.JSONDecodeError:
        return None

results = []
for obj in OBJECTS:
    sys.stderr.write(f"Querying {obj}...\n")
    sys.stderr.flush()

    # Get count
    data = run_soql(f"SELECT COUNT(Id) FROM {obj}")
    if data and data.get("result", {}).get("records"):
        count = data["result"]["records"][0].get("expr0", 0)
    else:
        # Try with totalSize
        if data and "result" in data:
            count = "QUERY_ERROR"
        else:
            count = "FAILED"
        results.append({"object": obj, "count": count, "min_date": "N/A", "max_date": "N/A"})
        continue

    min_date = "N/A"
    max_date = "N/A"

    if count and int(count) > 0:
        # Get date range
        date_data = run_soql(f"SELECT MIN(CreatedDate) minD, MAX(CreatedDate) maxD FROM {obj}")
        if date_data and date_data.get("result", {}).get("records"):
            rec = date_data["result"]["records"][0]
            min_d = rec.get("minD", "")
            max_d = rec.get("maxD", "")
            min_date = min_d[:10] if min_d else "N/A"
            max_date = max_d[:10] if max_d else "N/A"

    results.append({"object": obj, "count": count, "min_date": min_date, "max_date": max_date})
    print(f"{obj}|{count}|{min_date}|{max_date}")
    sys.stdout.flush()

# Write full results to JSON
with open("/Users/rahulbhatnagar/pluang-sf-analysis/sf_audit_results.json", "w") as f:
    json.dump(results, f, indent=2)

print("\n=== AUDIT COMPLETE ===")
