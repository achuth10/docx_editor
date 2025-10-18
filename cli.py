#!/usr/bin/env python3
"""
DOCX Editor CLI

A command-line interface for editing DOCX files using Claude's code execution tool.

Usage:
    python cli.py edit input.docx -o output.docx -a "Make all headings bold"
    python cli.py edit input.docx --action "Replace 'foo' with 'bar' and save as 'output.docx'"
    python cli.py create -o document.docx -a "Create a business letter template"
"""

import argparse
import sys
import os
from pathlib import Path
from docx_editor import DocxEditor


def setup_parser():
    """Setup the argument parser with all CLI options."""
    parser = argparse.ArgumentParser(
        description="Edit DOCX files using Claude's AI-powered code execution",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Edit a document with specific instructions
  %(prog)s edit input.docx -o output.docx -a "Make all headings bold and add page numbers"

  # Use a multi-line action from a file
  %(prog)s edit input.docx -o output.docx -f instructions.txt

  # Create a new document from scratch
  %(prog)s create -o letter.docx -a "Create a professional business letter template"

  # Batch process with a template
  %(prog)s edit template.docx -o contract.docx -a "Replace [NAME] with 'John Doe'"

  # Multi-step editing (interactive)
  %(prog)s multi-step input.docx
        """
    )

    # Global options
    parser.add_argument(
        '--api-key',
        help='Anthropic API key (or set ANTHROPIC_API_KEY env variable)',
        default=None
    )
    parser.add_argument(
        '-v', '--verbose',
        action='store_true',
        help='Enable verbose output'
    )
    parser.add_argument(
        '--no-skill',
        action='store_true',
        help='Use direct code execution instead of DOCX skill (not recommended)'
    )

    # Subcommands
    subparsers = parser.add_subparsers(dest='command', help='Command to execute')

    # EDIT command
    edit_parser = subparsers.add_parser('edit', help='Edit an existing DOCX file')
    edit_parser.add_argument(
        'input',
        help='Input DOCX file path'
    )
    edit_parser.add_argument(
        '-o', '--output',
        help='Output DOCX file path (default: input_edited.docx)',
        default=None
    )
    edit_parser.add_argument(
        '-a', '--action',
        help='Editing instructions as a string',
        default=None
    )
    edit_parser.add_argument(
        '-f', '--file',
        help='File containing editing instructions',
        default=None
    )

    # CREATE command
    create_parser = subparsers.add_parser('create', help='Create a new DOCX file from scratch')
    create_parser.add_argument(
        '-o', '--output',
        required=True,
        help='Output DOCX file path'
    )
    create_parser.add_argument(
        '-a', '--action',
        help='Creation instructions as a string',
        default=None
    )
    create_parser.add_argument(
        '-f', '--file',
        help='File containing creation instructions',
        default=None
    )

    # MULTI-STEP command
    multi_parser = subparsers.add_parser(
        'multi-step',
        help='Interactive multi-step editing workflow'
    )
    multi_parser.add_argument(
        'input',
        help='Input DOCX file path'
    )
    multi_parser.add_argument(
        '-o', '--output',
        help='Final output DOCX file path',
        default=None
    )

    # BATCH command
    batch_parser = subparsers.add_parser('batch', help='Batch process multiple files')
    batch_parser.add_argument(
        'input',
        help='Input DOCX file or template'
    )
    batch_parser.add_argument(
        '-d', '--data',
        required=True,
        help='CSV file with replacement data'
    )
    batch_parser.add_argument(
        '-o', '--output-dir',
        help='Output directory (default: current directory)',
        default='.'
    )

    return parser


def get_instructions(args):
    """Get instructions from either --action or --file argument."""
    if args.action:
        return args.action
    elif args.file:
        if not os.path.exists(args.file):
            print(f"Error: Instructions file not found: {args.file}")
            sys.exit(1)
        with open(args.file, 'r') as f:
            return f.read()
    else:
        print("Error: Either --action or --file must be provided")
        sys.exit(1)


def command_edit(args, editor):
    """Handle the 'edit' command."""
    # Check input file exists
    if not os.path.exists(args.input):
        print(f"Error: Input file not found: {args.input}")
        sys.exit(1)

    # Get instructions
    instructions = get_instructions(args)

    # Determine output path
    if args.output is None:
        input_path = Path(args.input)
        args.output = f"{input_path.stem}_edited{input_path.suffix}"

    if args.verbose:
        print(f"Input file: {args.input}")
        print(f"Output file: {args.output}")
        print(f"Instructions: {instructions[:100]}..." if len(instructions) > 100 else f"Instructions: {instructions}")

    # Add save instruction if not present
    if "save" not in instructions.lower():
        instructions += f"\n\nSave the edited document as '{Path(args.output).name}'"

    print(f"\n🔄 Processing {args.input}...")

    # Execute the edit
    try:
        result = editor.edit_and_download(
            input_file=args.input,
            edit_instructions=instructions,
            output_file=args.output
        )

        if result:
            print(f"\n✅ Success! Edited document saved to: {os.path.abspath(result)}")
        else:
            print("\n⚠️  Warning: No output file was created.")
            print("The editing may have completed, but no file was saved.")

    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)


def command_create(args, editor):
    """Handle the 'create' command."""
    # Get instructions
    instructions = get_instructions(args)

    # Add save instruction if not present
    if "save" not in instructions.lower():
        instructions += f"\n\nSave the document as '{Path(args.output).name}'"

    if args.verbose:
        print(f"Output file: {args.output}")
        print(f"Instructions: {instructions[:100]}..." if len(instructions) > 100 else f"Instructions: {instructions}")

    print(f"\n🔄 Creating new document...")

    # Execute the creation
    try:
        response = editor.client.beta.messages.create(
            model="claude-sonnet-4-5",
            betas=["code-execution-2025-08-25"],
            max_tokens=4096,
            messages=[{
                "role": "user",
                "content": instructions
            }],
            tools=[{
                "type": "code_execution_20250825",
                "name": "code_execution"
            }]
        )

        # Print Claude's response if verbose
        if args.verbose:
            print("\n--- Claude's Response ---")
            for item in response.content:
                if hasattr(item, 'text'):
                    print(item.text)
            print("--- End Response ---\n")

        # Extract and download file
        file_ids = editor.extract_file_ids(response)

        if file_ids:
            result = editor.download_file(file_ids[0], args.output)
            print(f"\n✅ Success! Created document saved to: {os.path.abspath(result)}")
        else:
            print("\n⚠️  Warning: No file was created.")
            print("Check your instructions to ensure the document is saved.")

    except Exception as e:
        print(f"\n❌ Error: {str(e)}")
        sys.exit(1)


def command_multi_step(args, editor):
    """Handle the 'multi-step' command for interactive editing."""
    # Check input file exists
    if not os.path.exists(args.input):
        print(f"Error: Input file not found: {args.input}")
        sys.exit(1)

    print(f"\n📄 Multi-step editing mode for: {args.input}")
    print("Enter your editing instructions for each step.")
    print("Type 'done' when finished, or 'cancel' to abort.\n")

    # Upload the file once
    print("Uploading document...")
    file_id = editor.upload_docx(args.input)

    step_number = 1
    responses = []

    while True:
        print(f"\n--- Step {step_number} ---")
        print("Enter instructions (type 'done' on a new line to finish):")

        # Read multi-line input
        lines = []
        while True:
            try:
                line = input()
                if line.strip().lower() == 'done':
                    break
                elif line.strip().lower() == 'cancel':
                    print("\n❌ Cancelled.")
                    sys.exit(0)
                lines.append(line)
            except EOFError:
                break

        if not lines:
            break

        instructions = '\n'.join(lines)

        # Add save instruction for the last step
        is_last_step = input("\nIs this the last step? (y/n): ").strip().lower() == 'y'

        if is_last_step and args.output:
            instructions += f"\n\nSave the final document as '{Path(args.output).name}'"
        elif is_last_step:
            instructions += f"\n\nSave the final document as 'output.docx'"

        # Execute the step
        print(f"\n🔄 Executing step {step_number}...")

        try:
            response = editor.edit_document(instructions, file_id)
            responses.append(response)

            # Show Claude's response
            for item in response.content:
                if hasattr(item, 'text'):
                    print(f"\n{item.text}")

            if is_last_step:
                break

            step_number += 1

        except Exception as e:
            print(f"\n❌ Error in step {step_number}: {str(e)}")
            retry = input("Retry this step? (y/n): ").strip().lower()
            if retry != 'y':
                break

    # Download the final result
    if responses:
        print("\n📥 Downloading final document...")
        file_ids = editor.extract_file_ids(responses[-1])

        if file_ids:
            output_path = args.output or 'output.docx'
            result = editor.download_file(file_ids[0], output_path)
            print(f"\n✅ Success! Final document saved to: {os.path.abspath(result)}")
        else:
            print("\n⚠️  No file was created in the final step.")


def command_batch(args, editor):
    """Handle the 'batch' command for processing multiple files."""
    import csv

    # Check input file exists
    if not os.path.exists(args.input):
        print(f"Error: Input file not found: {args.input}")
        sys.exit(1)

    # Check CSV file exists
    if not os.path.exists(args.data):
        print(f"Error: Data file not found: {args.data}")
        sys.exit(1)

    # Create output directory if needed
    os.makedirs(args.output_dir, exist_ok=True)

    print(f"\n📦 Batch processing with template: {args.input}")
    print(f"   Data file: {args.data}")
    print(f"   Output directory: {args.output_dir}\n")

    # Read CSV data
    with open(args.data, 'r') as f:
        reader = csv.DictReader(f)
        rows = list(reader)

    if not rows:
        print("Error: CSV file is empty")
        sys.exit(1)

    print(f"Found {len(rows)} records to process.\n")

    # Process each row
    success_count = 0
    for i, row in enumerate(rows, 1):
        print(f"[{i}/{len(rows)}] Processing: {row}")

        # Build replacement instructions
        replacements = []
        for key, value in row.items():
            replacements.append(f"- Replace '[{key}]' with '{value}'")

        # Determine output filename
        if 'output_filename' in row:
            output_file = os.path.join(args.output_dir, row['output_filename'])
        else:
            output_file = os.path.join(args.output_dir, f"output_{i}.docx")

        instructions = f"""
Process this document with the following replacements:
{chr(10).join(replacements)}

Save the result as '{Path(output_file).name}'
"""

        try:
            result = editor.edit_and_download(
                input_file=args.input,
                edit_instructions=instructions,
                output_file=output_file
            )

            if result:
                print(f"  ✅ Saved to: {result}")
                success_count += 1
            else:
                print(f"  ⚠️  Warning: No file created")

        except Exception as e:
            print(f"  ❌ Error: {str(e)}")

        print()

    print(f"\n📊 Batch processing complete: {success_count}/{len(rows)} successful")


def main():
    """Main CLI entry point."""
    parser = setup_parser()
    args = parser.parse_args()

    # Check if command was provided
    if not args.command:
        parser.print_help()
        sys.exit(1)

    # Check API key
    api_key = args.api_key or os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        print("Error: Anthropic API key not found!")
        print("Set the ANTHROPIC_API_KEY environment variable or use --api-key")
        sys.exit(1)

    # Initialize editor
    try:
        use_skill = not args.no_skill
        editor = DocxEditor(api_key=api_key, use_skill=use_skill)

        if args.verbose:
            if use_skill:
                print("Using Anthropic DOCX skill (recommended)")
            else:
                print("Using direct code execution mode")

    except Exception as e:
        print(f"Error initializing editor: {str(e)}")
        sys.exit(1)

    # Route to appropriate command handler
    if args.command == 'edit':
        command_edit(args, editor)
    elif args.command == 'create':
        command_create(args, editor)
    elif args.command == 'multi-step':
        command_multi_step(args, editor)
    elif args.command == 'batch':
        command_batch(args, editor)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == '__main__':
    main()
