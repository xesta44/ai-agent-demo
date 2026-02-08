"""
RAG (Retrieval-Augmented Generation) module.
Loads documents, chunks them, embeds them, and retrieves relevant context.
"""

import os
from langchain_community.document_loaders import TextLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
import config


class KnowledgeBase:
    """Manages document ingestion and semantic retrieval."""

    def __init__(self):
        self.embeddings = OpenAIEmbeddings(
            model=config.EMBEDDING_MODEL,
            openai_api_key=config.OPENAI_API_KEY,
        )
        self.vectorstore = None
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=config.CHUNK_SIZE,
            chunk_overlap=config.CHUNK_OVERLAP,
        )

    def load_documents(self, directory: str = None):
        """Load and index all .txt and .md files from the docs directory."""
        docs_dir = directory or config.DOCS_DIR

        if not os.path.exists(docs_dir):
            print(f"⚠️  No docs directory found at {docs_dir}")
            return

        # Load text files
        loader = DirectoryLoader(
            docs_dir,
            glob="**/*.txt",
            loader_cls=TextLoader,
            show_progress=True,
        )
        documents = loader.load()

        # Also load markdown files
        md_loader = DirectoryLoader(
            docs_dir,
            glob="**/*.md",
            loader_cls=TextLoader,
            show_progress=True,
        )
        documents.extend(md_loader.load())

        if not documents:
            print("⚠️  No documents found")
            return

        # Split into chunks
        chunks = self.splitter.split_documents(documents)
        print(f"📄 Loaded {len(documents)} documents → {len(chunks)} chunks")

        # Create vector store
        self.vectorstore = Chroma.from_documents(
            documents=chunks,
            embedding=self.embeddings,
            persist_directory=config.CHROMA_DIR,
        )
        print("✅ Knowledge base indexed")

    def load_existing(self):
        """Load existing vector store from disk."""
        if os.path.exists(config.CHROMA_DIR):
            self.vectorstore = Chroma(
                persist_directory=config.CHROMA_DIR,
                embedding_function=self.embeddings,
            )
            count = self.vectorstore._collection.count()
            print(f"✅ Loaded existing knowledge base ({count} chunks)")
            return True
        return False

    def search(self, query: str, k: int = 3) -> list:
        """Search the knowledge base for relevant context."""
        if not self.vectorstore:
            return []

        results = self.vectorstore.similarity_search(query, k=k)
        return [
            {
                "content": doc.page_content,
                "source": doc.metadata.get("source", "unknown"),
            }
            for doc in results
        ]

    def format_context(self, results: list) -> str:
        """Format search results as context for the AI."""
        if not results:
            return ""

        context_parts = []
        for i, r in enumerate(results, 1):
            source = os.path.basename(r["source"])
            context_parts.append(f"[Source: {source}]\n{r['content']}")

        return "\n\n---\n\n".join(context_parts)
