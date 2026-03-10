#!/usr/bin/env python3
"""SF object describe - extract fields, types, and relationships for key objects."""
import subprocess
import json
import sys

KEY_OBJECTS = [
    "Case", "MessagingSession", "LiveChatTranscript", "ConversationEntry",
    "Knowledge__kav", "SurveyResponse", "Survey__c", "User_Feedback__c",
    "QA_Assessment__c", "JIRA_Comments__c", "Live_Chat_Message__c",
    "EmailMessage", "Agent_Response_Time__c", "Case_Owner_History__c",
    "Conversation", "LiveAgentSession", "LinkedArticle",
    "Article_FAQ_Activity__c", "PlayStore_Review__c", "User_Queries__c",
    "SurveyTaker__c", "SurveyQuestionResponse__c", "GuestArticleVote__c",
]

SKIP_FIELDS = {
    "Id", "IsDeleted", "CreatedDate", "CreatedById", "LastModifiedDate",
    "LastModifiedById", "SystemModstamp", "LastViewedDate", "LastReferencedDate",
    "LastActivityDate", "MasterRecordId",
}

def describe_object(obj_name):
    cmd = ["/usr/local/bin/sf", "sobject", "describe",
           "--sobject", obj_name,
           "--target-org", "plg-prod"]
    result = subprocess.run(cmd, capture_output=True, text=True, timeout=120)
    stdout = result.stdout
    json_start = stdout.find('{')
    if json_start == -1:
        return None
    try:
        return json.loads(stdout[json_start:])
    except json.JSONDecodeError:
        return None

all_describes = {}
for obj in KEY_OBJECTS:
    sys.stderr.write(f"Describing {obj}...\n")
    sys.stderr.flush()
    data = describe_object(obj)
    if not data:
        print(f"\n=== {obj} === FAILED")
        continue

    fields_info = []
    relationships = []
    for f in data.get("fields", []):
        name = f["name"]
        if name in SKIP_FIELDS:
            continue
        ftype = f["type"]
        ref_to = f.get("referenceTo", [])
        rel_name = f.get("relationshipName", "")
        field_rec = {"name": name, "type": ftype}
        if ref_to:
            field_rec["referenceTo"] = ref_to
            field_rec["relationshipName"] = rel_name
            relationships.append(f"{name} -> {','.join(ref_to)} (via {rel_name})")
        fields_info.append(field_rec)

    all_describes[obj] = {
        "fields": fields_info,
        "relationships": relationships,
        "label": data.get("label", obj),
        "queryable": data.get("queryable", False),
    }

    print(f"\n=== {obj} ({data.get('label', obj)}) ===")
    print(f"Queryable: {data.get('queryable', '?')}")
    print("Key fields:")
    for fi in fields_info:
        ref = f" -> {','.join(fi['referenceTo'])} (via {fi.get('relationshipName','')})" if fi.get('referenceTo') else ""
        print(f"  {fi['name']} ({fi['type']}){ref}")
    if relationships:
        print("Relationships:")
        for r in relationships:
            print(f"  {r}")
    sys.stdout.flush()

with open("/Users/rahulbhatnagar/pluang-sf-analysis/sf_describe_results.json", "w") as f:
    json.dump(all_describes, f, indent=2)

print("\n=== ALL DESCRIBES COMPLETE ===")
