import logging
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.documents import Document
from rich import print


# Configure logging
logger = logging.getLogger(__name__)
print(f"[blue]Data loader module imported/executed successfully... [/blue]")      

def load_documents(file_path: str | Path) -> list[Document]:
    """
    Load documents from a PDF file.

    Args:
        file_path (str | Path): Path to the PDF file.

    Returns:
        list[Document]: Extracted PDF documents.

    Raises:
        FileNotFoundError: If the PDF file does not exist.
        ValueError: If the file is not a PDF.
        RuntimeError: If PDF loading fails.
    """

    file_path = Path(file_path).resolve()

    # Validate file existence
    if not file_path.is_file():
        raise FileNotFoundError(
            f"PDF file not found: {file_path}"
        )

    # Validate file extension
    if file_path.suffix.lower() != ".pdf":
        raise ValueError(
            f"Invalid file format: {file_path.suffix}"
        )

    logger.info("Loading PDF: %s", file_path)

    try:
        loader = PyPDFLoader(str(file_path))

        documents = loader.load()

        logger.info(
            "Successfully loaded %d documents",
            len(documents)
        )

        return documents

    except Exception as exc:
        logger.exception("Failed to load PDF: %s", file_path)
        raise RuntimeError(
            f"Unable to load PDF: {file_path}"
        ) from exc       