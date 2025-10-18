# Quick Reference Card

## What You're Using

This tool uses **Anthropic's official DOCX skill** - a production-ready, maintained solution for document editing. No python-docx library needed!

## Installation & Setup

```bash
pip install -r requirements.txt  # Just 'anthropic' package!
export ANTHROPIC_API_KEY='your-api-key-here'
```

## CLI Commands

### Edit Command
```bash
python cli.py edit INPUT -o OUTPUT -a "action description"
python cli.py edit INPUT -f instructions.txt
```

### Create Command
```bash
python cli.py create -o OUTPUT -a "create description"
python cli.py create -o OUTPUT -f instructions.txt
```

### Multi-Step (Interactive)
```bash
python cli.py multi-step INPUT -o OUTPUT
```

### Batch Processing
```bash
python cli.py batch TEMPLATE -d data.csv -o output_dir/
```

## Python API

### Simple Edit
```python
from docx_editor import DocxEditor
editor = DocxEditor()
editor.edit_and_download(
    "input.docx",
    "Make headings bold and save as 'output.docx'",
    "output.docx"
)
```

### Multi-Step
```python
editor = DocxEditor()
file_id = editor.upload_docx("doc.docx")
editor.edit_document("Step 1 instructions")
editor.edit_document("Step 2 instructions")
response = editor.edit_document("Step 3 and save as 'final.docx'")
file_ids = editor.extract_file_ids(response)
editor.download_file(file_ids[0], "final.docx")
```

## Common Actions

### Text Replacement
```bash
-a "Replace '[NAME]' with 'John Doe' and '[DATE]' with '2024-10-18'"
```

### Formatting
```bash
-a "Change font to Arial 11pt, make headings bold 14pt, line spacing 1.5"
```

### Add Elements
```bash
-a "Add title page, table of contents, headers/footers, page numbers"
```

### Tables
```bash
-a "Create a 4x3 table with headers: Name, Email, Phone"
```

## Batch Processing CSV Format

```csv
PLACEHOLDER1,PLACEHOLDER2,output_filename
value1,value2,output1.docx
value3,value4,output2.docx
```

Template uses: `[PLACEHOLDER1]`, `[PLACEHOLDER2]`

## File Locations

- **cli.py** - CLI interface
- **docx_editor.py** - Python library
- **CLI_GUIDE.md** - Full CLI documentation
- **USAGE_GUIDE.md** - Detailed usage guide
- **example_usage.py** - Code examples

## Tips

1. **Always save**: Include "save as 'filename.docx'" in instructions
2. **Be specific**: Detailed instructions = better results
3. **Use verbose**: Add `-v` flag to see Claude's reasoning
4. **Use files**: For long instructions, use `-f file.txt`
5. **Batch CSV**: Column names = placeholder names (without brackets)

## Help

```bash
python cli.py --help
python cli.py COMMAND --help
```

## Pricing

- Code execution: $0.05 per session-hour (5 min minimum)
- Files API: See Anthropic pricing

## Quick Examples

```bash
# Mail merge
python cli.py batch template.docx -d clients.csv -o output/

# Format document
python cli.py edit doc.docx -a "Arial 11pt, bold headings, page numbers"

# Create invoice
python cli.py create -o invoice.docx -a "Create invoice template with itemized table"

# Interactive editing
python cli.py multi-step draft.docx
```
