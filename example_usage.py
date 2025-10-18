"""
Practical examples of using the DOCX Editor

Run these examples to see the DOCX editor in action.
Make sure to update the file paths to your actual documents.
"""

from docx_editor import DocxEditor
import os


def example_1_simple_text_replacement():
    """Example 1: Simple text replacement and formatting"""
    print("=" * 60)
    print("Example 1: Simple Text Replacement")
    print("=" * 60)

    editor = DocxEditor()

    edit_instructions = """
    Please make the following edits to this DOCX file:

    1. Replace all instances of "TODO" with "COMPLETED"
    2. Replace "DRAFT" with "FINAL VERSION"
    3. Make all headings bold and increase their size to 14pt
    4. Change the document font to Arial
    5. Add line numbers
    6. Save the edited document as 'edited_document.docx'

    Use the python-docx library to accomplish this.
    """

    # Update the path to your actual document
    input_file = "sample_document.docx"

    if os.path.exists(input_file):
        result = editor.edit_and_download(
            input_file=input_file,
            edit_instructions=edit_instructions,
            output_file="example1_output.docx"
        )
        print(f"\n✓ Success! Edited document: {result}")
    else:
        print(f"\n✗ File not found: {input_file}")
        print("Please update the input_file path in the script.")


def example_2_add_table():
    """Example 2: Adding a formatted table"""
    print("\n" + "=" * 60)
    print("Example 2: Adding a Table")
    print("=" * 60)

    editor = DocxEditor()

    edit_instructions = """
    Please add a professional table to this document:

    1. Add a heading "Sales Report" in bold, 16pt before the table
    2. Create a table with the following structure:

       | Month     | Sales ($) | Target ($) | Achievement (%) |
       |-----------|-----------|------------|-----------------|
       | January   | 45,000    | 50,000     | 90%             |
       | February  | 52,000    | 50,000     | 104%            |
       | March     | 48,000    | 50,000     | 96%             |
       | April     | 55,000    | 50,000     | 110%            |

    3. Style the table:
       - Header row with bold text and light blue background
       - Alternating row colors (white and light gray)
       - Center-align all numbers
       - Add borders to all cells

    4. Add a note below the table: "* Achievement calculated as Sales/Target × 100"
    5. Save as 'table_document.docx'

    Use python-docx library for this task.
    """

    input_file = "base_document.docx"

    if os.path.exists(input_file):
        result = editor.edit_and_download(
            input_file=input_file,
            edit_instructions=edit_instructions,
            output_file="example2_output.docx"
        )
        print(f"\n✓ Success! Document with table: {result}")
    else:
        print(f"\n✗ File not found: {input_file}")
        print("Creating from scratch is also possible - just modify the instructions.")


def example_3_headers_footers():
    """Example 3: Adding headers, footers, and page numbers"""
    print("\n" + "=" * 60)
    print("Example 3: Headers, Footers, and Page Numbers")
    print("=" * 60)

    editor = DocxEditor()

    edit_instructions = """
    Please add headers and footers to this document:

    1. Add a header:
       - Left side: "Company Name: Acme Corp"
       - Right side: "Document Title: Annual Report"
       - Font: Arial, 10pt, Gray color
       - Add a bottom border line

    2. Add a footer:
       - Left side: "Confidential"
       - Center: Page numbers in format "Page X of Y"
       - Right side: "© 2024 Acme Corp"
       - Font: Arial, 9pt, Gray color
       - Add a top border line

    3. Make the header/footer different for the first page:
       - First page footer should only show "© 2024 Acme Corp" centered

    4. Save as 'formatted_document.docx'

    Use python-docx to implement this.
    """

    input_file = "report.docx"

    if os.path.exists(input_file):
        result = editor.edit_and_download(
            input_file=input_file,
            edit_instructions=edit_instructions,
            output_file="example3_output.docx"
        )
        print(f"\n✓ Success! Document with headers/footers: {result}")
    else:
        print(f"\n✗ File not found: {input_file}")


def example_4_multi_step_editing():
    """Example 4: Multi-step editing with container reuse"""
    print("\n" + "=" * 60)
    print("Example 4: Multi-Step Editing")
    print("=" * 60)

    editor = DocxEditor()

    input_file = "draft.docx"

    if not os.path.exists(input_file):
        print(f"\n✗ File not found: {input_file}")
        return

    # Step 1: Upload
    print("\nStep 1: Uploading document...")
    file_id = editor.upload_docx(input_file)

    # Step 2: Add title page
    print("\nStep 2: Adding title page...")
    response1 = editor.edit_document("""
        Add a professional title page at the beginning:
        - Title: "Technical Documentation" (centered, bold, 24pt)
        - Subtitle: "Version 2.0" (centered, 18pt)
        - Add 3 blank lines
        - Author: "Engineering Team" (centered, 12pt)
        - Date: "October 2024" (centered, 12pt)
        - Insert a page break after the title page
    """)

    # Step 3: Format content
    print("\nStep 3: Formatting content...")
    response2 = editor.edit_document("""
        Format the document content:
        - Set all heading 1 to Arial Bold, 16pt, dark blue
        - Set all heading 2 to Arial Bold, 14pt, blue
        - Set body text to Calibri, 11pt, black
        - Set line spacing to 1.15
        - Add 6pt spacing after paragraphs
    """)

    # Step 4: Add table of contents and finalize
    print("\nStep 4: Adding table of contents and finalizing...")
    response3 = editor.edit_document("""
        Finalize the document:
        - Add a "Table of Contents" page after the title page
        - Add page numbers (starting from page 3, the first content page)
        - Add a footer with "Confidential - Internal Use Only"
        - Save the final document as 'final_technical_doc.docx'
    """)

    # Download the result
    print("\nDownloading final document...")
    file_ids = editor.extract_file_ids(response3)

    if file_ids:
        result = editor.download_file(file_ids[0], "example4_output.docx")
        print(f"\n✓ Success! Final document: {result}")
    else:
        print("\n✗ No files were created. Check the instructions.")


def example_5_create_from_scratch():
    """Example 5: Create a document from scratch"""
    print("\n" + "=" * 60)
    print("Example 5: Create Document from Scratch")
    print("=" * 60)

    editor = DocxEditor()

    # For creating from scratch, we'll use just the edit_document method
    # without uploading a file first
    print("\nCreating a new document...")

    response = editor.client.beta.messages.create(
        model="claude-sonnet-4-5",
        betas=["code-execution-2025-08-25"],
        max_tokens=4096,
        messages=[{
            "role": "user",
            "content": """
            Create a new professional business letter document from scratch using python-docx:

            1. Set up the document with standard business letter formatting
            2. Add sender information (top right):
               John Doe
               123 Business St.
               City, State 12345
               john.doe@email.com

            3. Add date: October 18, 2024

            4. Add recipient information:
               Jane Smith
               Director of Operations
               ABC Corporation
               456 Corporate Ave.
               Business City, State 67890

            5. Add salutation: "Dear Ms. Smith,"

            6. Add body paragraphs:
               - Paragraph 1: "I am writing to express my interest in the Senior Developer position..."
               - Paragraph 2: "With over 5 years of experience in software development..."
               - Paragraph 3: "I would welcome the opportunity to discuss how my skills..."

            7. Add closing:
               "Sincerely,"
               [3 blank lines for signature]
               "John Doe"

            8. Format:
               - Use Arial 12pt
               - Single spacing
               - 1-inch margins
               - Professional appearance

            9. Save as 'business_letter.docx'
            """
        }],
        tools=[{
            "type": "code_execution_20250825",
            "name": "code_execution"
        }]
    )

    # Extract and download
    file_ids = editor.extract_file_ids(response)

    if file_ids:
        result = editor.download_file(file_ids[0], "example5_output.docx")
        print(f"\n✓ Success! Created new document: {result}")
    else:
        print("\n✗ No files were created. Check the response.")


def main():
    """Run all examples"""
    print("\n" + "=" * 60)
    print("DOCX Editor - Example Usage")
    print("=" * 60)
    print("\nNote: Update file paths in the examples before running.")
    print("Some examples require existing DOCX files.")
    print("\n")

    # Uncomment the examples you want to run:

    # example_1_simple_text_replacement()
    # example_2_add_table()
    # example_3_headers_footers()
    # example_4_multi_step_editing()
    # example_5_create_from_scratch()

    print("\n" + "=" * 60)
    print("Examples completed!")
    print("=" * 60)


if __name__ == "__main__":
    main()
