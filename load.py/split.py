from langchain_text_splitters import RecursiveCharacterTextSplitter

def split_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=100,
        chunk_overlap=20
    )

    chunks = splitter.create_documents([text])
    return chunks


if __name__ == "__main__":
    chunks = split_text(())

    print(len(chunks))
    print(chunks[0].page_content)