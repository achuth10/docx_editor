"""
DOCX Editor using Claude's DOCX Skill and Code Execution Tool

This script allows you to:
1. Upload a DOCX file to Claude's Files API
2. Make edits using Claude's DOCX skill with code execution capabilities
3. Retrieve the edited DOCX file

The DOCX skill provides optimized document editing capabilities with better
performance and reliability than using python-docx directly.

Requirements:
    pip install anthropic
"""

import os
from anthropic import Anthropic
from pathlib import Path
from typing import Optional, List, Dict


class DocxEditor:
    """A class to handle DOCX file editing using Claude's DOCX skill."""

    def __init__(self, api_key: Optional[str] = None, use_skill: bool = True):
        """
        Initialize the DOCX Editor.

        Args:
            api_key: Anthropic API key. If not provided, will use ANTHROPIC_API_KEY env variable.
            use_skill: Whether to use the DOCX skill (recommended) or direct code execution.
        """
        self.client = Anthropic(api_key=api_key or os.getenv("ANTHROPIC_API_KEY"))
        self.container_id = None
        self.uploaded_file_id = None
        self.use_skill = use_skill

    def upload_docx(self, file_path: str) -> str:
        """
        Upload a DOCX file to Claude's Files API.

        Args:
            file_path: Path to the DOCX file to upload

        Returns:
            file_id: The ID of the uploaded file
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File not found: {file_path}")

        if not file_path.lower().endswith('.docx'):
            raise ValueError("File must be a .docx file")

        print(f"Uploading {file_path}...")

        with open(file_path, "rb") as f:
            file_object = self.client.beta.files.upload(file=f)

        self.uploaded_file_id = file_object.id
        print(f"File uploaded successfully. File ID: {file_object.id}")

        return file_object.id

    def edit_document(self, edit_instructions: str, file_id: Optional[str] = None) -> Dict:
        """
        Edit the document using Claude's DOCX skill or code execution.

        Args:
            edit_instructions: Natural language instructions for editing the document
            file_id: Optional file ID. If not provided, uses the last uploaded file.

        Returns:
            response: The API response containing the execution results
        """
        file_id = file_id or self.uploaded_file_id

        if not file_id:
            raise ValueError("No file uploaded. Call upload_docx() first or provide a file_id.")

        print(f"Processing edit instructions: {edit_instructions}")

        # Build the container configuration
        container_config = {}

        if self.container_id:
            # Reuse existing container
            container_config["id"] = self.container_id

        if self.use_skill:
            # Add DOCX skill
            container_config["skills"] = [
                {
                    "type": "anthropic",
                    "skill_id": "docx",
                    "version": "latest"
                }
            ]

        # Determine beta headers
        betas = ["code-execution-2025-08-25", "files-api-2025-04-14"]
        if self.use_skill:
            betas.append("skills-2025-10-02")

        # Create the message with file upload and edit instructions
        response = self.client.beta.messages.create(
            container=container_config if container_config else None,
            model="claude-sonnet-4-5-20250929",
            betas=betas,
            max_tokens=4096,
            messages=[{
                "role": "user",
                "content": [
                    {"type": "text", "text": edit_instructions},
                    {"type": "container_upload", "file_id": file_id}
                ]
            }],
            tools=[{
                "type": "code_execution_20250825",
                "name": "code_execution"
            }]
        )

        # Store container ID for reuse
        if hasattr(response, 'container') and response.container:
            self.container_id = response.container.id
            print(f"Container ID: {self.container_id}")

        return response

    def extract_file_ids(self, response) -> List[str]:
        """
        Extract file IDs from the API response.

        Args:
            response: The API response from edit_document()

        Returns:
            List of file IDs created during code execution
        """
        file_ids = []

        for item in response.content:
            if item.type == 'bash_code_execution_tool_result':
                content_item = item.content
                if content_item.type == 'bash_code_execution_result':
                    for file in content_item.content:
                        if hasattr(file, 'file_id'):
                            file_ids.append(file.file_id)

        return file_ids

    def download_file(self, file_id: str, output_path: Optional[str] = None) -> str:
        """
        Download a file from Claude's Files API.

        Args:
            file_id: The ID of the file to download
            output_path: Optional output path. If not provided, uses the original filename.

        Returns:
            The path where the file was saved
        """
        print(f"Downloading file {file_id}...")

        # Get file metadata to retrieve the filename
        file_metadata = self.client.beta.files.retrieve_metadata(file_id)

        # Determine output path
        if output_path is None:
            output_path = file_metadata.filename

        # Download file content
        file_content = self.client.beta.files.download(file_id)

        # Write to file
        file_content.write_to_file(output_path)

        print(f"File downloaded successfully to: {output_path}")
        return output_path

    def edit_and_download(
        self,
        input_file: str,
        edit_instructions: str,
        output_file: Optional[str] = None
    ) -> str:
        """
        Complete workflow: upload, edit, and download a DOCX file.

        Args:
            input_file: Path to the input DOCX file
            edit_instructions: Natural language instructions for editing
            output_file: Optional output path for the edited file

        Returns:
            Path to the downloaded edited file
        """
        # Upload the file
        file_id = self.upload_docx(input_file)

        # Edit the document
        response = self.edit_document(edit_instructions, file_id)

        # Print Claude's response
        print("\n--- Claude's Response ---")
        for item in response.content:
            if hasattr(item, 'text'):
                print(item.text)
        print("--- End Response ---\n")

        # Extract file IDs from the response
        file_ids = self.extract_file_ids(response)

        if not file_ids:
            print("Warning: No files were created during editing.")
            return None

        # Download the first file (usually the edited document)
        if output_file is None:
            # Create output filename based on input filename
            input_path = Path(input_file)
            output_file = f"{input_path.stem}_edited{input_path.suffix}"

        downloaded_path = self.download_file(file_ids[0], output_file)

        return downloaded_path


def main():
    """Example usage of the DocxEditor class."""

    # Initialize the editor
    editor = DocxEditor()

    # Example 1: Simple workflow
    print("=== Example 1: Simple Edit ===")

    # Define your edit instructions
    edit_instructions = """
    Please edit this DOCX file with the following changes:
    1. Change all occurrences of "Company" to "Organization"
    2. Make all headings bold
    3. Add a footer with "Page X of Y" format
    4. Save the edited document as 'edited_document.docx'
    """

    # Process the document (uncomment and update path to use)
    # result_path = editor.edit_and_download(
    #     input_file="input_document.docx",
    #     edit_instructions=edit_instructions,
    #     output_file="output_document.docx"
    # )
    # print(f"Edited document saved to: {result_path}")

    # Example 2: Multi-step editing with container reuse
    print("\n=== Example 2: Multi-step Editing ===")

    # Upload once
    # file_id = editor.upload_docx("document.docx")

    # First edit
    # response1 = editor.edit_document("Add a title page with the title 'Annual Report 2024'")

    # Second edit (reuses the same container)
    # response2 = editor.edit_document("Add a table of contents after the title page")

    # Third edit
    # response3 = editor.edit_document("Save the final document as 'final_report.docx'")

    # Download the result
    # file_ids = editor.extract_file_ids(response3)
    # if file_ids:
    #     editor.download_file(file_ids[0], "final_report.docx")

    print("\nExamples defined. Uncomment the code to run actual edits.")


if __name__ == "__main__":
    main()
