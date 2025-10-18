# CLI Usage Guide

The DOCX Editor now includes a powerful command-line interface (CLI) that allows you to edit documents using simple command-line arguments.

## Installation

```bash
# Install dependencies
pip install -r requirements.txt

# Set your API key
export ANTHROPIC_API_KEY='your-api-key-here'

# Make the CLI executable (optional)
chmod +x cli.py
```

## Commands Overview

The CLI supports four main commands:

1. **`edit`** - Edit an existing DOCX file
2. **`create`** - Create a new DOCX file from scratch
3. **`multi-step`** - Interactive multi-step editing workflow
4. **`batch`** - Batch process multiple files with data from CSV

## Quick Start

### Basic Edit

```bash
python cli.py edit input.docx -o output.docx -a "Make all headings bold"
```

### Create from Scratch

```bash
python cli.py create -o letter.docx -a "Create a professional business letter template"
```

### View Help

```bash
python cli.py --help
python cli.py edit --help
python cli.py create --help
```

## Command Reference

### 1. Edit Command

Edit an existing DOCX file with natural language instructions.

**Syntax:**
```bash
python cli.py edit INPUT [-o OUTPUT] [-a ACTION | -f FILE] [-v]
```

**Arguments:**
- `INPUT` - Path to input DOCX file (required)
- `-o, --output` - Output file path (default: `input_edited.docx`)
- `-a, --action` - Editing instructions as a string
- `-f, --file` - File containing editing instructions
- `-v, --verbose` - Enable verbose output

**Examples:**

```bash
# Simple text replacement
python cli.py edit document.docx -o fixed.docx -a "Replace 'draft' with 'final'"

# Multiple actions
python cli.py edit report.docx -a "Make headings bold, add page numbers, and save as 'report.docx'"

# Use instructions from a file
python cli.py edit contract.docx -f instructions.txt -o final_contract.docx

# Verbose output
python cli.py edit doc.docx -v -a "Add a table of contents"
```

**Instructions File Example** (`instructions.txt`):
```
Please edit this document:
1. Change the title to "Q4 2024 Report"
2. Make all section headings bold and size 14pt
3. Add page numbers in the footer
4. Add a table of contents after the title page
5. Save as 'edited_document.docx'
```

Then run:
```bash
python cli.py edit input.docx -f instructions.txt
```

### 2. Create Command

Create a new DOCX file from scratch.

**Syntax:**
```bash
python cli.py create -o OUTPUT [-a ACTION | -f FILE] [-v]
```

**Arguments:**
- `-o, --output` - Output file path (required)
- `-a, --action` - Creation instructions as a string
- `-f, --file` - File containing creation instructions
- `-v, --verbose` - Enable verbose output

**Examples:**

```bash
# Create a business letter
python cli.py create -o letter.docx -a "Create a professional business letter template with company letterhead, date, recipient address, salutation, body paragraphs, and signature block"

# Create a report template
python cli.py create -o report_template.docx -a "Create a technical report template with title page, table of contents placeholder, executive summary section, and 3 main sections with headings"

# Use creation instructions from file
python cli.py create -o document.docx -f creation_instructions.txt
```

**Creation Instructions Example:**
```bash
python cli.py create -o meeting_notes.docx -a "
Create a meeting notes template with:
- Title: 'Meeting Notes Template'
- Date field
- Attendees list (bullet points)
- Agenda section with numbered items
- Notes section with space for writing
- Action items table with columns: Item, Owner, Due Date, Status
- Save as 'meeting_notes.docx'
"
```

### 3. Multi-Step Command

Interactive mode for complex multi-step editing workflows.

**Syntax:**
```bash
python cli.py multi-step INPUT [-o OUTPUT]
```

**Arguments:**
- `INPUT` - Path to input DOCX file (required)
- `-o, --output` - Final output file path (default: `output.docx`)

**Example:**

```bash
python cli.py multi-step draft.docx -o final_report.docx
```

**Interactive Session:**
```
📄 Multi-step editing mode for: draft.docx
Enter your editing instructions for each step.
Type 'done' when finished, or 'cancel' to abort.

Uploading document...
File uploaded successfully. File ID: file_abc123

--- Step 1 ---
Enter instructions (type 'done' on a new line to finish):
Add a professional title page with the title "Annual Report 2024"
done

Is this the last step? (y/n): n

🔄 Executing step 1...

--- Step 2 ---
Enter instructions (type 'done' on a new line to finish):
Format all headings to Arial Bold 14pt
Add line spacing of 1.5 throughout
done

Is this the last step? (y/n): y

🔄 Executing step 2...

📥 Downloading final document...
✅ Success! Final document saved to: /path/to/final_report.docx
```

### 4. Batch Command

Process multiple files using data from a CSV file (perfect for mail merge).

**Syntax:**
```bash
python cli.py batch INPUT -d DATA [-o OUTPUT_DIR]
```

**Arguments:**
- `INPUT` - Template DOCX file (required)
- `-d, --data` - CSV file with replacement data (required)
- `-o, --output-dir` - Output directory (default: current directory)

**Example:**

1. **Create a template** (`contract_template.docx`) with placeholders:
   ```
   This contract is between [COMPANY_NAME] and [CLIENT_NAME].

   Project: [PROJECT_NAME]
   Amount: [AMOUNT]
   Date: [DATE]
   ```

2. **Create a CSV file** (`clients.csv`):
   ```csv
   COMPANY_NAME,CLIENT_NAME,PROJECT_NAME,AMOUNT,DATE,output_filename
   Acme Corp,John Doe,Website Redesign,$10000,2024-10-18,contract_john_doe.docx
   TechStart,Jane Smith,Mobile App,$25000,2024-10-19,contract_jane_smith.docx
   BizCo,Bob Johnson,Consulting,$15000,2024-10-20,contract_bob_johnson.docx
   ```

3. **Run the batch command:**
   ```bash
   python cli.py batch contract_template.docx -d clients.csv -o contracts/
   ```

4. **Output:**
   ```
   📦 Batch processing with template: contract_template.docx
      Data file: clients.csv
      Output directory: contracts/

   Found 3 records to process.

   [1/3] Processing: {'COMPANY_NAME': 'Acme Corp', 'CLIENT_NAME': 'John Doe', ...}
     ✅ Saved to: contracts/contract_john_doe.docx

   [2/3] Processing: {'COMPANY_NAME': 'TechStart', 'CLIENT_NAME': 'Jane Smith', ...}
     ✅ Saved to: contracts/contract_jane_smith.docx

   [3/3] Processing: {'COMPANY_NAME': 'BizCo', 'CLIENT_NAME': 'Bob Johnson', ...}
     ✅ Saved to: contracts/contract_bob_johnson.docx

   📊 Batch processing complete: 3/3 successful
   ```

## Global Options

These options work with all commands:

- `--api-key KEY` - Specify Anthropic API key (overrides environment variable)
- `-v, --verbose` - Enable verbose output

**Example:**
```bash
python cli.py edit doc.docx -a "Fix formatting" --api-key sk-ant-... -v
```

## Common Use Cases

### 1. Quick Text Replacement

```bash
python cli.py edit letter.docx -o personalized.docx -a "Replace '[NAME]' with 'John Smith' and '[DATE]' with 'October 18, 2024'"
```

### 2. Formatting Changes

```bash
python cli.py edit document.docx -a "Change all text to Arial 11pt, make headings bold 14pt, set line spacing to 1.5"
```

### 3. Add Headers and Footers

```bash
python cli.py edit report.docx -a "Add header with 'Q4 Report' on left and page numbers on right, add footer with 'Confidential'"
```

### 4. Create Invoice Template

```bash
python cli.py create -o invoice.docx -a "Create an invoice template with company header, invoice number, date, bill to section, itemized table (Description, Quantity, Price, Total), subtotal, tax, and grand total"
```

### 5. Complex Multi-Step Workflow

```bash
# Start interactive mode
python cli.py multi-step annual_report.docx -o final_annual_report.docx

# Then enter steps:
# Step 1: Add title page
# Step 2: Add table of contents
# Step 3: Format all sections
# Step 4: Add charts and tables
# Step 5: Add page numbers and finalize
```

### 6. Mail Merge for Contracts

```bash
# Prepare: template.docx with [CLIENT], [AMOUNT], etc.
# Prepare: clients.csv with columns matching placeholders
python cli.py batch template.docx -d clients.csv -o output_contracts/
```

### 7. Using Instructions from File

Create `format_instructions.txt`:
```
Please apply the following formatting:
1. Title: Arial Bold 24pt, centered
2. Section headings: Arial Bold 16pt, dark blue
3. Body text: Calibri 11pt
4. Line spacing: 1.15
5. Paragraph spacing: 6pt after
6. Page margins: 1 inch all sides
7. Add page numbers in footer (center)
8. Add header with document title on left
9. Save as 'formatted_document.docx'
```

Run:
```bash
python cli.py edit draft.docx -f format_instructions.txt
```

## Tips and Best Practices

### 1. Always Specify Output

While not required, it's good practice to explicitly specify the output file:

```bash
# Good
python cli.py edit doc.docx -o final.docx -a "..."

# Works but less clear
python cli.py edit doc.docx -a "..."
```

### 2. Tell Claude to Save

The CLI automatically adds a save instruction, but being explicit helps:

```bash
python cli.py edit doc.docx -a "Make headings bold. Save as 'formatted.docx'"
```

### 3. Use Multi-line Actions

For complex edits, use multi-line strings:

```bash
python cli.py edit doc.docx -a "
1. Add a title page with company logo
2. Add table of contents
3. Format all headings consistently
4. Add page numbers
5. Save as 'final_doc.docx'
"
```

### 4. Use Files for Complex Instructions

For very complex instructions, use a file:

```bash
python cli.py edit doc.docx -f my_instructions.txt -v
```

### 5. Check Verbose Output

Use `-v` to see Claude's reasoning:

```bash
python cli.py edit doc.docx -v -a "Format document professionally"
```

### 6. CSV Column Names = Placeholders

In batch mode, CSV column names become placeholders:

CSV columns: `NAME`, `EMAIL`, `PHONE`
Template placeholders: `[NAME]`, `[EMAIL]`, `[PHONE]`

## Troubleshooting

### Error: "API key not found"

**Solution:**
```bash
export ANTHROPIC_API_KEY='your-key-here'
# Or
python cli.py edit doc.docx --api-key your-key-here -a "..."
```

### Error: "Input file not found"

**Solution:** Check the file path is correct:
```bash
ls -l input.docx  # Verify file exists
python cli.py edit ./path/to/input.docx -a "..."
```

### Warning: "No file was created"

**Solution:** Make sure to tell Claude to save the file:
```bash
python cli.py edit doc.docx -a "Make changes and save as 'output.docx'"
```

### Batch processing fails

**Solution:** Check your CSV format:
- First row must be headers
- Column names should match placeholders (without brackets)
- Optionally include `output_filename` column

## Examples Directory

Here are some ready-to-use examples:

### Example 1: Format Academic Paper

```bash
python cli.py edit paper.docx -f - << 'EOF'
Format this academic paper:
1. Title: Times New Roman 16pt, bold, centered
2. Author names: 12pt, centered
3. Abstract: Italic, 10pt, indented
4. Section headings: 14pt bold, numbered (1, 2, 3...)
5. Subsection headings: 12pt bold, numbered (1.1, 1.2...)
6. Body text: Times New Roman 12pt, justified
7. Line spacing: Double
8. Page numbers: Bottom center, starting from page 2
9. References: Hanging indent
10. Save as 'formatted_paper.docx'
EOF
```

### Example 2: Create Meeting Minutes

```bash
python cli.py create -o minutes.docx -a "
Create a meeting minutes document with:
- Header: 'Meeting Minutes - [Company Name]'
- Meeting date and time fields
- Attendees list
- Agenda items (numbered list)
- Discussion notes section
- Action items table with columns: Action, Owner, Due Date, Status
- Next meeting details
- Footer with page numbers
- Save as 'minutes.docx'
"
```

### Example 3: Certificate Generator

**certificates.csv:**
```csv
NAME,COURSE,DATE,INSTRUCTOR,output_filename
John Doe,Python Programming,Oct 18 2024,Dr. Smith,cert_john_doe.docx
Jane Smith,Data Science,Oct 18 2024,Dr. Smith,cert_jane_smith.docx
```

**Command:**
```bash
python cli.py batch certificate_template.docx -d certificates.csv -o certificates/
```

## Integration with Scripts

You can easily integrate the CLI into your own scripts:

**Bash Script:**
```bash
#!/bin/bash

for file in *.docx; do
    python cli.py edit "$file" -o "formatted_$file" -a "Apply corporate formatting"
done
```

**Python Script:**
```python
import subprocess

files = ['doc1.docx', 'doc2.docx', 'doc3.docx']

for file in files:
    subprocess.run([
        'python', 'cli.py', 'edit', file,
        '-a', 'Make all headings bold'
    ])
```

## Advanced Usage

### Piping Instructions

```bash
echo "Make all text Arial and save as 'output.docx'" | python cli.py edit doc.docx -f -
```

### Environment Variables

```bash
export ANTHROPIC_API_KEY='sk-ant-...'
export DEFAULT_OUTPUT_DIR='./processed'

python cli.py batch template.docx -d data.csv -o "$DEFAULT_OUTPUT_DIR"
```

### JSON Data (via Python)

For more complex data structures, use the Python API directly rather than the CLI.

## Summary

The CLI provides four powerful commands:

| Command | Use Case | Example |
|---------|----------|---------|
| `edit` | Edit existing files | `cli.py edit doc.docx -a "..."` |
| `create` | Create new files | `cli.py create -o new.docx -a "..."` |
| `multi-step` | Interactive editing | `cli.py multi-step doc.docx` |
| `batch` | Bulk processing | `cli.py batch tpl.docx -d data.csv` |

All commands support natural language instructions, making document automation simple and intuitive!
