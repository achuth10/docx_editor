# Complete Usage Guide

## Installation

```bash
# Clone or download this repository
cd docx-editor

# Install dependencies
pip install -r requirements.txt

# Set your API key
export ANTHROPIC_API_KEY='your-api-key-here'
```

## How It Works

The DOCX editor uses three key components:

1. **Files API**: Uploads your DOCX file to Claude's secure environment
2. **Code Execution Tool**: Claude runs Python code (using python-docx) to edit your document
3. **File Download**: Retrieves the edited document back to your machine

```
Your Computer          Claude API           Code Execution Sandbox
    |                      |                        |
    |--[1] Upload DOCX---->|                        |
    |                      |--[2] Send to Sandbox-->|
    |                      |                        |--[3] Edit with python-docx
    |                      |                        |
    |                      |<--[4] Return edited----|
    |<-[5] Download File---|                        |
```

## Quick Start (3 Steps)

### Step 1: Create a sample DOCX file

You can use any DOCX file, or create one in Microsoft Word with some sample text.

### Step 2: Edit `quickstart.py`

```python
INPUT_FILE = "my_document.docx"  # Your file
OUTPUT_FILE = "edited_document.docx"  # Where to save

EDIT_INSTRUCTIONS = """
Replace 'foo' with 'bar' and make all headings bold.
Save as 'edited_document.docx'
"""
```

### Step 3: Run it

```bash
python quickstart.py
```

That's it! Your edited document will be saved.

## Common Use Cases

### 1. Mail Merge / Template Filling

```python
from docx_editor import DocxEditor

editor = DocxEditor()

# Replace placeholders in a template
instructions = """
Replace the following placeholders:
- [CLIENT_NAME] → "Acme Corporation"
- [DATE] → "October 18, 2024"
- [AMOUNT] → "$50,000"
- [PROJECT] → "Website Redesign"

Save as 'filled_contract.docx'
"""

editor.edit_and_download(
    "contract_template.docx",
    instructions,
    "filled_contract.docx"
)
```

### 2. Formatting Cleanup

```python
instructions = """
Clean up this document:
1. Remove all extra blank lines (more than one consecutive blank line)
2. Set consistent font: Arial 11pt for body, Arial Bold 14pt for headings
3. Fix line spacing: 1.15 throughout
4. Add proper paragraph spacing: 6pt after each paragraph
5. Ensure all bullet points use the same style
6. Save as 'cleaned_document.docx'
"""

editor.edit_and_download("messy_doc.docx", instructions)
```

### 3. Adding Professional Elements

```python
instructions = """
Enhance this document:
1. Add a professional title page with:
   - Document title (centered, 24pt, bold)
   - Author name
   - Date
   - Company logo placeholder

2. Add a table of contents on page 2

3. Add headers:
   - Left: Document title
   - Right: Page X of Y

4. Add footers:
   - Left: "Confidential"
   - Right: "© 2024 Company Name"

5. Number all pages (except title page)

6. Save as 'professional_document.docx'
"""

editor.edit_and_download("basic_doc.docx", instructions)
```

### 4. Data to Document

```python
instructions = """
Create a report document with the following data:

1. Title: "Q4 2024 Sales Report"

2. Executive Summary:
   "Total sales reached $500,000, representing 25% growth over Q3."

3. Create a table with this data:
   Region    | Q3 Sales  | Q4 Sales  | Growth
   ---------|-----------|-----------|-------
   North    | $120,000  | $150,000  | 25%
   South    | $100,000  | $125,000  | 25%
   East     | $90,000   | $112,500  | 25%
   West     | $90,000   | $112,500  | 25%

4. Add a bar chart showing regional sales (if possible)

5. Format professionally with:
   - Heading styles
   - Color-coded table
   - Page numbers

6. Save as 'sales_report.docx'
"""

editor.edit_and_download(
    "blank.docx",  # Can even start with a blank doc
    instructions
)
```

### 5. Batch Processing Multiple Documents

```python
from docx_editor import DocxEditor

editor = DocxEditor()

# Process multiple contracts
clients = [
    {"name": "Alice Johnson", "project": "Website", "amount": "$10,000"},
    {"name": "Bob Smith", "project": "App Development", "amount": "$25,000"},
    {"name": "Carol White", "project": "Consulting", "amount": "$15,000"},
]

for client in clients:
    instructions = f"""
    Fill in the contract template:
    - Replace [CLIENT_NAME] with "{client['name']}"
    - Replace [PROJECT] with "{client['project']}"
    - Replace [AMOUNT] with "{client['amount']}"
    - Replace [DATE] with "October 18, 2024"

    Save as 'contract_{client['name'].replace(' ', '_')}.docx'
    """

    editor.edit_and_download(
        "contract_template.docx",
        instructions,
        f"contract_{client['name'].replace(' ', '_')}.docx"
    )

print("All contracts generated!")
```

## Advanced: Multi-Step Workflow

For complex documents, you can break the work into steps:

```python
editor = DocxEditor()

# Upload once
file_id = editor.upload_docx("draft.docx")

# Step 1: Content edits
print("Step 1: Editing content...")
editor.edit_document("""
- Fix all spelling errors
- Replace technical jargon with plain language
- Add section headings where missing
""")

# Step 2: Formatting
print("Step 2: Applying formatting...")
editor.edit_document("""
- Apply consistent heading styles
- Set font to Arial throughout
- Add line spacing 1.15
- Add paragraph spacing 6pt
""")

# Step 3: Add elements
print("Step 3: Adding professional elements...")
response = editor.edit_document("""
- Add title page
- Add table of contents
- Add headers and footers with page numbers
- Save as 'final_document.docx'
""")

# Download
file_ids = editor.extract_file_ids(response)
editor.download_file(file_ids[0], "final_document.docx")
```

## Pro Tips

### 1. Be Specific in Instructions

❌ Bad:
```python
"Make it look professional"
```

✅ Good:
```python
"""
Apply professional formatting:
- Title: Arial Bold 24pt, centered
- Headings: Arial Bold 14pt, dark blue (#1F4E78)
- Body: Calibri 11pt, black
- Line spacing: 1.15
- Margins: 1 inch all sides
"""
```

### 2. Always Tell Claude to Save

❌ Bad:
```python
"Add a table with sales data"
```

✅ Good:
```python
"Add a table with sales data and save as 'output.docx'"
```

### 3. Use python-docx Terminology

Claude understands python-docx library well. Use terms like:
- "Add a paragraph"
- "Add a run with bold formatting"
- "Create a table with X rows and Y columns"
- "Set the style to 'Heading 1'"
- "Add a section break"

### 4. Reference Specific Locations

```python
"""
In the second paragraph, change the font to bold.
After the first table, add a new section titled "Analysis".
At the end of the document, add a signature block.
"""
```

### 5. Check What Was Created

```python
response = editor.edit_document(instructions)

# See what Claude did
for item in response.content:
    if hasattr(item, 'text'):
        print(item.text)

# Check if files were created
file_ids = editor.extract_file_ids(response)
print(f"Files created: {len(file_ids)}")
```

## Troubleshooting

### Problem: "No files created"

**Solution**: Make sure you explicitly tell Claude to save:
```python
instructions = """
... your edits ...
Save the document as 'output.docx'
"""
```

### Problem: "File not found in sandbox"

**Solution**: Upload files via Files API first:
```python
file_id = editor.upload_docx("input.docx")
editor.edit_document(instructions, file_id)
```

### Problem: Edit didn't work as expected

**Solution**: Be more specific or break into smaller steps:
```python
# Instead of one complex instruction
instructions = "Make it look professional with tables and charts"

# Break it down
step1 = "Add a table with the sales data"
step2 = "Format the table with colored headers"
step3 = "Add a chart after the table"
```

### Problem: Container expired

**Solution**: Simply create a new editor:
```python
# Containers last 30 days
editor = DocxEditor()  # Creates a new container
```

## What python-docx Can Do

Claude has full access to python-docx capabilities:

✅ **Text Operations**
- Add, modify, delete paragraphs
- Change fonts, sizes, colors
- Bold, italic, underline
- Subscript, superscript
- Text alignment

✅ **Formatting**
- Styles (Heading 1, Heading 2, etc.)
- Line spacing
- Paragraph spacing
- Indentation
- Bullets and numbering

✅ **Document Elements**
- Tables (with formatting)
- Images (if available in sandbox)
- Headers and footers
- Page numbers
- Page breaks
- Section breaks

✅ **Advanced**
- Custom styles
- Table of contents
- Different first page
- Different odd/even pages
- Watermarks (as text)

❌ **Limitations**
- No internet access (can't download external images)
- No access to local files (except uploaded ones)
- Can't execute certain system-level operations

## Cost Estimate

Based on Anthropic pricing:

- **Code execution**: $0.05 per session-hour (minimum 5 minutes)
- **Files API**: Storage costs apply

Examples:
- Simple edit (1 file, < 5 min): ~$0.05
- Batch processing (10 files, < 5 min each): ~$0.50
- Complex multi-step workflow (30 min): ~$0.025

Actual costs may vary. Check [Anthropic pricing](https://www.anthropic.com/pricing) for details.

## Next Steps

1. **Try the quickstart**: Run `quickstart.py` with your own file
2. **Explore examples**: Check `example_usage.py` for more patterns
3. **Customize**: Modify `docx_editor.py` for your specific needs
4. **Integrate**: Add this to your automation workflows

## Resources

- [Claude Code Execution Docs](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/code-execution)
- [Files API Docs](https://docs.anthropic.com/en/docs/build-with-claude/files)
- [python-docx Documentation](https://python-docx.readthedocs.io/)
- [python-docx Examples](https://python-docx.readthedocs.io/en/latest/user/quickstart.html)

## Support

For issues or questions:
- Check the troubleshooting section above
- Review the python-docx documentation
- Consult Claude API documentation
- Examine the example files in this repository
