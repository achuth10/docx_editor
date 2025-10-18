# DOCX Editor with Claude DOCX Skill

A Python tool that leverages **Claude's official DOCX skill** and code execution capabilities to edit Microsoft Word (.docx) files using natural language instructions.

The DOCX skill provides optimized, production-ready document editing capabilities maintained by Anthropic, ensuring better performance and reliability than using python-docx directly.

## Features

- 📤 Upload DOCX files to Claude's Files API
- ✨ **Uses Anthropic's official DOCX skill** for optimized editing
- ✏️ Edit documents using natural language instructions
- 📥 Download edited documents
- 🔄 Container reuse for multi-step editing workflows
- 💻 **Command-line interface (CLI)** for quick editing
- 📦 Batch processing with CSV data
- 🎯 Production-ready with maintained skill updates

## Installation

```bash
pip install -r requirements.txt
```

Or install dependencies individually:

```bash
pip install anthropic
```

> **Note**: The `python-docx` library is no longer required as the DOCX skill is used by default.

## Setup

Set your Anthropic API key as an environment variable:

```bash
export ANTHROPIC_API_KEY='your-api-key-here'
```

Or pass it directly when using the tools.

## What is the DOCX Skill?

The **DOCX skill** is an official Anthropic-managed skill that provides optimized document editing capabilities. Benefits include:

- ✅ **Maintained by Anthropic** - Regular updates and improvements
- ✅ **Optimized performance** - Better than direct python-docx usage
- ✅ **Production-ready** - Tested and reliable for real-world use
- ✅ **Automatic updates** - Use `version: "latest"` to stay current
- ✅ **No manual library management** - Everything runs in Claude's container

The skill runs in Claude's code execution environment and handles all document operations automatically.

## Quick Start

### CLI (Easiest Way)

```bash
# Edit a document
python cli.py edit input.docx -o output.docx -a "Make all headings bold"

# Create a new document
python cli.py create -o letter.docx -a "Create a business letter template"

# Batch process with CSV data
python cli.py batch template.docx -d data.csv -o output_dir/

# See all options
python cli.py --help
```

**👉 See [CLI_GUIDE.md](CLI_GUIDE.md) for complete CLI documentation.**

### Python API

### Simple Edit Example

```python
from docx_editor import DocxEditor

# Initialize the editor
editor = DocxEditor()

# Define your edits
edit_instructions = """
Please edit this DOCX file:
1. Replace all instances of "draft" with "final"
2. Make all headings bold and size 16
3. Add page numbers in the footer
4. Save as 'edited_document.docx'
"""

# Process the document
result_path = editor.edit_and_download(
    input_file="input.docx",
    edit_instructions=edit_instructions,
    output_file="output.docx"
)

print(f"Edited document saved to: {result_path}")
```

### Advanced Multi-Step Editing

```python
from docx_editor import DocxEditor

editor = DocxEditor()

# Upload the document once
file_id = editor.upload_docx("report.docx")

# Step 1: Add title page
response1 = editor.edit_document("""
    Add a professional title page with:
    - Title: "Q4 2024 Financial Report"
    - Subtitle: "Annual Review"
    - Company logo placeholder
    - Date: December 2024
""")

# Step 2: Format content (reuses same container)
response2 = editor.edit_document("""
    Format the document:
    - Set all headings to Arial, Bold, 14pt
    - Set body text to Calibri, 11pt
    - Add 1.5 line spacing
""")

# Step 3: Add elements
response3 = editor.edit_document("""
    Add the following:
    - Table of contents after title page
    - Page numbers in footer (starting from page 2)
    - Header with company name on all pages except title
    - Save as 'final_report.docx'
""")

# Download the final result
file_ids = editor.extract_file_ids(response3)
if file_ids:
    editor.download_file(file_ids[0], "final_report.docx")
```

## API Reference

### `DocxEditor`

Main class for handling DOCX file operations.

#### `__init__(api_key: Optional[str] = None)`

Initialize the editor.

**Parameters:**
- `api_key`: Anthropic API key (optional, uses `ANTHROPIC_API_KEY` env var if not provided)

#### `upload_docx(file_path: str) -> str`

Upload a DOCX file to Claude's Files API.

**Parameters:**
- `file_path`: Path to the DOCX file

**Returns:**
- `file_id`: ID of the uploaded file

#### `edit_document(edit_instructions: str, file_id: Optional[str] = None) -> Dict`

Edit the document using natural language instructions.

**Parameters:**
- `edit_instructions`: Natural language description of desired edits
- `file_id`: Optional file ID (uses last uploaded file if not provided)

**Returns:**
- API response containing execution results

#### `download_file(file_id: str, output_path: Optional[str] = None) -> str`

Download a file from Claude's Files API.

**Parameters:**
- `file_id`: ID of the file to download
- `output_path`: Optional output path (uses original filename if not provided)

**Returns:**
- Path where the file was saved

#### `edit_and_download(input_file: str, edit_instructions: str, output_file: Optional[str] = None) -> str`

Complete workflow: upload, edit, and download.

**Parameters:**
- `input_file`: Path to input DOCX file
- `edit_instructions`: Natural language editing instructions
- `output_file`: Optional output path

**Returns:**
- Path to the downloaded edited file

## Example Use Cases

### 1. Text Replacement and Formatting

```python
editor = DocxEditor()

instructions = """
1. Replace all instances of '[NAME]' with 'John Smith'
2. Replace all instances of '[DATE]' with 'October 18, 2024'
3. Make all section headers bold and blue
4. Set font to Arial throughout the document
5. Save as 'personalized_letter.docx'
"""

editor.edit_and_download("template.docx", instructions, "output.docx")
```

### 2. Adding Tables and Charts

```python
instructions = """
Using the python-docx library:
1. Add a table after the first paragraph with the following data:
   - Headers: Quarter, Revenue, Expenses, Profit
   - Q1: $100K, $60K, $40K
   - Q2: $120K, $70K, $50K
   - Q3: $150K, $80K, $70K
   - Q4: $180K, $90K, $90K
2. Format the table with a professional style
3. Add a title above the table: "Quarterly Financial Summary"
4. Save as 'financial_report.docx'
"""

editor.edit_and_download("base_report.docx", instructions)
```

### 3. Document Merging

```python
instructions = """
1. Read the content from 'section1.docx', 'section2.docx', and 'section3.docx'
2. Combine them into a single document
3. Add page breaks between sections
4. Add a table of contents at the beginning
5. Number all pages
6. Save as 'merged_document.docx'

Note: You may need to handle file reading appropriately within the sandbox.
"""

editor.edit_and_download("main.docx", instructions, "merged.docx")
```

### 4. Batch Processing

```python
editor = DocxEditor()

documents = [
    ("contract1.docx", "John Doe", "2024-10-18"),
    ("contract2.docx", "Jane Smith", "2024-10-19"),
    ("contract3.docx", "Bob Johnson", "2024-10-20"),
]

for input_file, name, date in documents:
    instructions = f"""
    1. Replace '[CLIENT_NAME]' with '{name}'
    2. Replace '[DATE]' with '{date}'
    3. Save as '{input_file.replace('.docx', '_final.docx')}'
    """

    editor.edit_and_download(
        input_file,
        instructions,
        input_file.replace('.docx', '_final.docx')
    )
```

### 5. Adding Headers, Footers, and Page Numbers

```python
instructions = """
Using python-docx:
1. Add a header with the company logo (placeholder text) on the left and document title on the right
2. Add a footer with:
   - Left: "Confidential"
   - Center: Page numbers in "Page X of Y" format
   - Right: Current date
3. Apply to all pages except the first page
4. Save as 'formatted_document.docx'
"""

editor.edit_and_download("input.docx", instructions, "output.docx")
```

## What Claude Can Do

Claude has access to the full `python-docx` library and can:

- ✅ Read and modify text content
- ✅ Change formatting (fonts, sizes, colors, bold, italic, etc.)
- ✅ Add/modify paragraphs and runs
- ✅ Create and format tables
- ✅ Add headers and footers
- ✅ Insert page numbers
- ✅ Add page breaks and section breaks
- ✅ Modify styles
- ✅ Add images (if available in the sandbox)
- ✅ Create new documents from scratch
- ✅ Merge content from multiple sources

## Limitations

- **Sandbox environment**: No internet access (can't download external resources)
- **Pre-installed libraries**: Only libraries available in the sandbox can be used
- **File size**: Subject to Files API limits
- **Execution time**: Long-running operations may timeout

## Troubleshooting

### No files created

If `extract_file_ids()` returns an empty list, ensure your instructions explicitly tell Claude to save the file:

```python
instructions = """
... your edits ...
Finally, save the document as 'output.docx'
"""
```

### Container expired

Containers expire after 30 days. If you get a container expired error, simply create a new editor instance.

### File not found in sandbox

Remember that each API call with code execution runs in a sandbox. Files must be uploaded via the Files API or created within the same container session.

## Pricing

- **Code execution**: $0.05 per session-hour (minimum 5 minutes)
- **Files API**: See [Anthropic pricing](https://www.anthropic.com/pricing)

## License

This is example code provided for educational purposes. Feel free to modify and use as needed.

## Documentation

- **[DOCX_SKILL_GUIDE.md](DOCX_SKILL_GUIDE.md)** - Complete guide to using the DOCX skill
- **[CLI_GUIDE.md](CLI_GUIDE.md)** - Complete command-line interface guide
- **[USAGE_GUIDE.md](USAGE_GUIDE.md)** - Comprehensive usage guide with examples
- **[example_usage.py](example_usage.py)** - 5 detailed code examples

## Additional Resources

- [Claude Code Execution Documentation](https://docs.anthropic.com/en/docs/build-with-claude/tool-use/code-execution)
- [Files API Documentation](https://docs.anthropic.com/en/docs/build-with-claude/files)
- [python-docx Documentation](https://python-docx.readthedocs.io/)
