# DOCX Skill Guide

## What is the DOCX Skill?

The **DOCX skill** is an official Anthropic-managed Agent Skill that provides production-ready Microsoft Word document editing capabilities. It's part of Claude's Agent Skills system and runs in the code execution environment.

### Key Benefits

| Feature | DOCX Skill | Direct python-docx |
|---------|------------|-------------------|
| **Maintenance** | Maintained by Anthropic | Self-managed |
| **Performance** | Optimized | Standard |
| **Updates** | Automatic (use `latest`) | Manual |
| **Reliability** | Production-tested | Varies |
| **Setup** | Zero configuration | Requires library |
| **Expertise** | Built-in best practices | Manual implementation |

### How It Works

1. **Skill Activation**: When you specify the DOCX skill in the container, Claude gains access to optimized document editing capabilities
2. **Auto-Discovery**: Claude automatically uses the skill when working with DOCX files
3. **Code Execution**: The skill runs in Claude's secure code execution environment
4. **File Output**: Edited documents are returned via the Files API

## Using the DOCX Skill

### Basic Setup

```python
from docx_editor import DocxEditor

# Initialize with DOCX skill (default)
editor = DocxEditor()

# Or explicitly enable it
editor = DocxEditor(use_skill=True)

# Disable skill (not recommended)
editor = DocxEditor(use_skill=False)
```

### CLI Usage

```bash
# Use DOCX skill (default, recommended)
python cli.py edit input.docx -o output.docx -a "Make headings bold"

# Disable skill if needed
python cli.py edit input.docx --no-skill -a "Make headings bold"
```

### Direct API Usage

If you want to use the DOCX skill directly with the Anthropic API:

```python
import anthropic

client = anthropic.Anthropic()

# Upload your DOCX file
with open("document.docx", "rb") as f:
    file_obj = client.beta.files.upload(file=f)

# Use the DOCX skill
response = client.beta.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=4096,
    betas=["code-execution-2025-08-25", "skills-2025-10-02", "files-api-2025-04-14"],
    container={
        "skills": [
            {
                "type": "anthropic",
                "skill_id": "docx",
                "version": "latest"
            }
        ]
    },
    messages=[{
        "role": "user",
        "content": [
            {"type": "text", "text": "Make all headings bold and save as 'output.docx'"},
            {"type": "container_upload", "file_id": file_obj.id}
        ]
    }],
    tools=[{
        "type": "code_execution_20250825",
        "name": "code_execution"
    }]
)

# Extract and download the result
for item in response.content:
    if item.type == 'bash_code_execution_tool_result':
        content_item = item.content
        if content_item.type == 'bash_code_execution_result':
            for file in content_item.content:
                if hasattr(file, 'file_id'):
                    file_metadata = client.beta.files.retrieve_metadata(
                        file.file_id,
                        betas=["files-api-2025-04-14"]
                    )
                    file_content = client.beta.files.download(
                        file.file_id,
                        betas=["files-api-2025-04-14"]
                    )
                    file_content.write_to_file(file_metadata.filename)
                    print(f"Downloaded: {file_metadata.filename}")
```

## Capabilities

The DOCX skill can handle all common document editing tasks:

### Text Operations
- ✅ Find and replace text
- ✅ Change fonts, sizes, colors
- ✅ Apply formatting (bold, italic, underline)
- ✅ Text alignment and indentation

### Document Structure
- ✅ Add/modify headings and paragraphs
- ✅ Create and format tables
- ✅ Insert page breaks and section breaks
- ✅ Manage document sections

### Advanced Features
- ✅ Headers and footers
- ✅ Page numbers
- ✅ Table of contents
- ✅ Bullet points and numbering
- ✅ Styles and themes

### Professional Elements
- ✅ Company branding
- ✅ Templates and formatting
- ✅ Charts and diagrams (if supported)
- ✅ Document metadata

## Best Practices

### 1. Use `latest` Version

Always use the `latest` version to get improvements automatically:

```python
container={
    "skills": [{
        "type": "anthropic",
        "skill_id": "docx",
        "version": "latest"  # Recommended
    }]
}
```

### 2. Be Specific in Instructions

The DOCX skill understands natural language well, but being specific helps:

❌ **Vague:**
```
"Format the document nicely"
```

✅ **Specific:**
```
"Apply the following formatting:
- Title: Arial Bold 24pt, centered
- Headings: Arial Bold 16pt, dark blue
- Body: Calibri 11pt, justified
- Line spacing: 1.5
- Save as 'formatted_document.docx'"
```

### 3. Always Specify Output Filename

Tell the skill what to name the output file:

```python
instructions = """
Edit the document as requested.
Save the result as 'final_report.docx'
"""
```

### 4. Container Reuse for Multi-Step Edits

Reuse the container for complex workflows:

```python
editor = DocxEditor()

# Upload once
file_id = editor.upload_docx("draft.docx")

# Step 1
editor.edit_document("Add title page")

# Step 2 (reuses container)
editor.edit_document("Format all headings")

# Step 3 (reuses container)
response = editor.edit_document("Add headers/footers and save as 'final.docx'")

# Download
file_ids = editor.extract_file_ids(response)
editor.download_file(file_ids[0], "final.docx")
```

### 5. Combine with Other Skills

The DOCX skill works well with other Anthropic skills:

```python
response = client.beta.messages.create(
    model="claude-sonnet-4-5-20250929",
    max_tokens=4096,
    betas=["code-execution-2025-08-25", "skills-2025-10-02"],
    container={
        "skills": [
            {"type": "anthropic", "skill_id": "docx", "version": "latest"},
            {"type": "anthropic", "skill_id": "xlsx", "version": "latest"},
            {"type": "anthropic", "skill_id": "pptx", "version": "latest"}
        ]
    },
    messages=[{
        "role": "user",
        "content": "Analyze data.xlsx, create a report in Word, and a presentation"
    }],
    tools=[{"type": "code_execution_20250825", "name": "code_execution"}]
)
```

## Common Use Cases

### 1. Mail Merge

```python
editor = DocxEditor()

clients = [
    {"name": "John Doe", "email": "john@example.com"},
    {"name": "Jane Smith", "email": "jane@example.com"}
]

for client in clients:
    instructions = f"""
    Replace [NAME] with '{client['name']}'
    Replace [EMAIL] with '{client['email']}'
    Save as 'letter_{client['name'].replace(' ', '_')}.docx'
    """
    editor.edit_and_download("template.docx", instructions)
```

### 2. Format Standardization

```python
instructions = """
Standardize this document to company formatting:
- Headings: Arial Bold 14pt, dark blue (#003366)
- Body: Calibri 11pt, black
- Line spacing: 1.15
- Margins: 1 inch all sides
- Add company header on all pages
- Add page numbers in footer
- Save as 'standardized.docx'
"""

editor.edit_and_download("input.docx", instructions)
```

### 3. Report Generation

```python
instructions = """
Create a professional report:
1. Add title page with "Q4 2024 Report"
2. Add table of contents
3. Format existing content with proper headings
4. Add page numbers (starting from page 3)
5. Add headers with "Q4 2024 | Company Name"
6. Save as 'q4_report.docx'
"""

editor.edit_and_download("draft_report.docx", instructions)
```

### 4. Document Assembly

```python
# Use the skill to combine multiple sections
instructions = """
This document will be combined with other sections.
Ensure all formatting is consistent:
- Remove any existing headers/footers
- Use Heading 1 for section titles
- Use Heading 2 for subsections
- Body text: Times New Roman 12pt
- Save as 'section_1_formatted.docx'
"""

editor.edit_and_download("section_1.docx", instructions)
```

## Skill Versioning

### Available Versions

- `latest` - Always uses the most recent version (recommended)
- Date-based versions - e.g., `20251013` for stability

### Checking Available Versions

```python
import anthropic

client = anthropic.Anthropic()

# List all skills
skills = client.beta.skills.list(betas=["skills-2025-10-02"])

# Find DOCX skill
for skill in skills.data:
    if skill.id == "docx" and skill.source == "anthropic":
        print(f"DOCX Skill: {skill.display_title}")
        print(f"Latest version: {skill.latest_version}")

# List versions
versions = client.beta.skills.versions.list(
    skill_id="docx",
    betas=["skills-2025-10-02"]
)

for version in versions.data:
    print(f"Version: {version.version} (created: {version.created_at})")
```

### When to Pin Versions

**Use `latest` when:**
- You want automatic improvements
- You're in active development
- You want the newest features

**Pin to specific version when:**
- You need reproducible builds
- You're in production with critical workflows
- You need to test before updating

```python
# For production stability
container={
    "skills": [{
        "type": "anthropic",
        "skill_id": "docx",
        "version": "20251013"  # Pin to specific date
    }]
}
```

## Troubleshooting

### Issue: "No files created"

**Problem**: The skill didn't output a file.

**Solution**: Always tell the skill to save the file:

```python
instructions = """
...your edits...
Save the result as 'output.docx'
"""
```

### Issue: "Skill not available"

**Problem**: Missing beta headers or skill ID.

**Solution**: Ensure all required betas are included:

```python
betas=["code-execution-2025-08-25", "skills-2025-10-02", "files-api-2025-04-14"]
```

### Issue: "Container expired"

**Problem**: Trying to reuse a container older than 30 days.

**Solution**: Create a new editor instance:

```python
editor = DocxEditor()  # Fresh container
```

### Issue: Edits not applied correctly

**Problem**: Instructions too vague or ambiguous.

**Solution**: Be more specific and break into steps:

```python
# Instead of one vague instruction
"Make it look professional"

# Use specific steps
"""
Step 1: Change title font to Arial Bold 24pt, centered
Step 2: Set all headings to Arial Bold 16pt, dark blue
Step 3: Set body text to Calibri 11pt, justified
Step 4: Add 1.5 line spacing
Step 5: Save as 'output.docx'
"""
```

## Performance Tips

1. **Batch operations**: Group multiple edits in one instruction
2. **Reuse containers**: Don't create new containers for each edit
3. **Use specific instructions**: Clearer instructions = faster execution
4. **Leverage skill expertise**: Let the skill handle complex formatting

## Migration from python-docx

If you're currently using python-docx directly, migrating is simple:

### Before (Direct python-docx)

```python
editor = DocxEditor(use_skill=False)  # Old way
instructions = "Use python-docx library to make headings bold"
```

### After (DOCX Skill)

```python
editor = DocxEditor()  # New way (default)
instructions = "Make headings bold"
```

The skill handles the implementation details automatically!

## Resources

- [Agent Skills Documentation](https://docs.anthropic.com/en/docs/agents-and-tools/agent-skills/overview)
- [Skills API Reference](https://docs.anthropic.com/en/api/skills/list-skills)
- [Code Execution Tool](https://docs.anthropic.com/en/docs/agents-and-tools/tool-use/code-execution-tool)
- [Files API Documentation](https://docs.anthropic.com/en/api/files-content)

## Summary

The DOCX skill provides:

✅ **Production-ready** document editing
✅ **Maintained** by Anthropic
✅ **Optimized** performance
✅ **Automatic** updates
✅ **Simple** integration

Use it as the default for all DOCX editing tasks!
