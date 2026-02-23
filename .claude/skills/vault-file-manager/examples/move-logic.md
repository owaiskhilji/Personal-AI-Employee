# File Movement Logic Examples

## Moving a File from Inbox to Needs_Action

### Scenario
A new task has been received in the Inbox and needs to be categorized as requiring action.

### Steps

1. **Identify the source file**
   ```
   AI_Employee_Vault/
   └── Inbox/
       └── task_new_feature_request.md
   ```

2. **Check file contents and metadata**
   - Verify the file has proper header with status: Inbox
   - Confirm the task description and requirements
   - Determine if it needs immediate action

3. **Update the file metadata**
   ```markdown
   ---
   status: Needs_Action
   priority: High
   created_date: 2026-02-22
   due_date: 2026-02-29
   assigned_to: team_member_name
   tags: [feature, development]
   dependencies: []
   related_files: []
   ---
   ```

4. **Move the file**
   ```bash
   mv "AI_Employee_Vault/Inbox/task_new_feature_request.md" "AI_Employee_Vault/Needs_Action/task_new_feature_request.md"
   ```

5. **Update Dashboard.md**
   ```markdown
   ## File Movement Log
   - 2026-02-22: task_new_feature_request.md moved from Inbox to Needs_Action
   ```

6. **Update folder statistics in Dashboard.md**
   ```markdown
   ## Folder Statistics
   - Inbox: 2 files
   - Needs_Action: 5 files
   - Needs_Approval: 1 file
   - Done: 12 files
   ```

### Automation Script Example
```bash
#!/bin/bash
# move_from_inbox_to_needs_action.sh

SOURCE_FILE=$1
TARGET_FOLDER="AI_Employee_Vault/Needs_Action/"
DASHBOARD_FILE="AI_Employee_Vault/Dashboard.md"
DATE=$(date +%Y-%m-%d)

if [ ! -f "$SOURCE_FILE" ]; then
    echo "Error: Source file does not exist"
    exit 1
fi

# Extract filename
FILENAME=$(basename "$SOURCE_FILE")

# Update the status in the file
sed -i "s/status: Inbox/status: Needs_Action/" "$SOURCE_FILE"

# Move the file
mv "$SOURCE_FILE" "$TARGET_FOLDER$FILENAME"

# Update dashboard
echo "- $DATE: $FILENAME moved from Inbox to Needs_Action" >> "$DASHBOARD_FILE"

echo "File moved successfully from Inbox to Needs_Action"
```

### Validation Checks
- [ ] Source file exists in Inbox
- [ ] Target folder exists
- [ ] File metadata updated correctly
- [ ] File physically moved
- [ ] Dashboard updated with movement log
- [ ] Folder statistics updated in dashboard