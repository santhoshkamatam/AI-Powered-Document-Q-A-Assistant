
def split_documents(documents, chunk_size=1000, overlap=200):

    if chunk_size <= 0:
        raise ValueError("Chunk size must be positive")

    if overlap < 0 or overlap >= chunk_size:
        raise ValueError("Invalid overlap")

    all_chunks = []

    for document in documents:

        text = document["text"]
        words = text.split()

        current_chunk = []
        current_length = 0

        for word in words:

            word_length = len(word) + 1

            if current_length + word_length > chunk_size:

                if current_chunk:

                    all_chunks.append({
                        "text": " ".join(current_chunk),
                        "source": document["source"],
                        "page": document["page"]
                    })

                # Preserve overlapping words
                overlap_words = []
                overlap_length = 0

                for previous_word in reversed(current_chunk):

                    length = len(previous_word) + 1

                    if overlap_length + length > overlap:
                        break

                    overlap_words.insert(0, previous_word)
                    overlap_length += length

                current_chunk = overlap_words
                current_length = overlap_length

            current_chunk.append(word)
            current_length += word_length

        if current_chunk:

            all_chunks.append({
                "text": " ".join(current_chunk),
                "source": document["source"],
                "page": document["page"]
            })

    return all_chunks
