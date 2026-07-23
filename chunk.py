from pathlib import Path

def load_chunks(corpus_dir="corpus"):
    chunks = []
    for path in sorted(Path(corpus_dir).glob("*.txt")):
        paragraphs = path.read_text().split("\n\n")
        chunk_id = 0
        for para in paragraphs:
            text = para.strip()
            if len(text) < 40:
                continue
            chunks.append({
                "source": path.name,
                "chunk_id": chunk_id,
                "text": text,
            })
            chunk_id += 1
    return chunks

if __name__ == "__main__":
    chunks = load_chunks()
    by_file = {}
    for c in chunks:
        by_file[c["source"]] = by_file.get(c["source"], 0) + 1
    for name, count in by_file.items():
        print(f"{name}: {count} chunks")
    print(f"Total: {len(chunks)} chunks\n")
    for c in chunks:
        if c["source"] == "faq.txt":
            print(f"--- {c['source']} #{c['chunk_id']} ---\n{c['text']}\n")