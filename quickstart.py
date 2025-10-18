"""
Quick Start Script for DOCX Editor

This is the simplest way to get started with editing DOCX files.
Just update the variables below and run!
"""

from docx_editor import DocxEditor
import os

# ============================================
# CONFIGURATION - Update these values
# ============================================

# Your input DOCX file path
INPUT_FILE = "your_document.docx"

# Your output DOCX file path
OUTPUT_FILE = "edited_document.docx"

# Your editing instructions (what you want Claude to do)
EDIT_INSTRUCTIONS = """
Please make the following edits to this document:

1. Replace "Hello" with "Greetings"
2. Make all headings bold
3. Add page numbers in the footer
4. Save the edited document as 'edited_document.docx'

Use the python-docx library to make these changes.
"""

# ============================================
# MAIN SCRIPT - No need to modify below
# ============================================

def main():
    """Run the DOCX editor with your configuration"""

    print("=" * 60)
    print("DOCX Editor - Quick Start")
    print("=" * 60)

    # Check if API key is set
    if not os.getenv("ANTHROPIC_API_KEY"):
        print("\n❌ Error: ANTHROPIC_API_KEY environment variable not set!")
        print("\nPlease set your API key:")
        print("  export ANTHROPIC_API_KEY='your-api-key-here'")
        return

    # Check if input file exists
    if not os.path.exists(INPUT_FILE):
        print(f"\n❌ Error: Input file not found: {INPUT_FILE}")
        print("\nPlease update INPUT_FILE in this script to point to your DOCX file.")
        return

    # Initialize the editor
    print(f"\n📄 Input file: {INPUT_FILE}")
    print(f"📝 Output file: {OUTPUT_FILE}")
    print(f"\n🤖 Starting Claude Code Execution...")

    try:
        editor = DocxEditor()

        # Process the document
        result_path = editor.edit_and_download(
            input_file=INPUT_FILE,
            edit_instructions=EDIT_INSTRUCTIONS,
            output_file=OUTPUT_FILE
        )

        if result_path:
            print(f"\n✅ Success! Your edited document is ready:")
            print(f"   {os.path.abspath(result_path)}")
        else:
            print("\n⚠️  Warning: No output file was created.")
            print("   Check your edit instructions to ensure Claude saves the file.")

    except Exception as e:
        print(f"\n❌ Error occurred: {str(e)}")
        print("\nTroubleshooting tips:")
        print("  1. Ensure your API key is valid")
        print("  2. Check that the input file is a valid DOCX file")
        print("  3. Verify you have the required libraries installed:")
        print("     pip install -r requirements.txt")

    print("\n" + "=" * 60)


if __name__ == "__main__":
    main()
