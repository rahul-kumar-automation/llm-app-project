from .data_loader import load_documents
from config.settings import PDF_PATH
from rich import print

loaded_documents = load_documents(PDF_PATH)
# print(f"Loaded {len(loaded_documents)} documents from {PDF_PATH}")
print(f"[green]Loaded {len(loaded_documents)} documents from {PDF_PATH}[/green]")
print(f"[green]First document content preview:[/green]\n {loaded_documents[0].page_content}")