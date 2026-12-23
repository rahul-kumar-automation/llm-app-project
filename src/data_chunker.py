from rich import print
from langchain_text_splitters import RecursiveCharacterTextSplitter

# loaded_documents = load_documents(PDF_PATH)
print(f"[blue]Data chunker module imported/executed successfully... [/blue]")

def document_chunker(documents, chunk_size=500, chunk_overlap=50):
    """
    Chunk the loaded documents into smaller pieces.

    Args:
        documents (list[Document]): List of loaded documents.
        chunk_size (int): Size of each chunk in characters.
        chunk_overlap (int): Overlap between chunks in characters.

    Returns:
        list[Document]: List of chunked documents.
    """
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        length_function=len,
        separators=["\n\n", "\n", " ", ""]
    )

    chunked_documents = text_splitter.split_documents(documents)
    print(f"[green]Chunked into {len(chunked_documents)} pieces[/green]")
    
    return chunked_documents