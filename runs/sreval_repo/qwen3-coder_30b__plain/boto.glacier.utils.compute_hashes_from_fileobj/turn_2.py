def compute_hashes_from_fileobj(fileobj, chunk_size=1024 * 1024):
    linear_hash = hashlib.sha256()
    chunks = []
    
    # Read file in fixed-size binary chunks
    while True:
        chunk = fileobj.read(chunk_size)
        if not chunk:
            break
            
        # Ensure we're working with bytes
        if not isinstance(chunk, bytes):
            chunk = chunk.encode(getattr(fileobj, 'encoding', '') or 'utf-8')
            
        # Update linear hash with the chunk
        linear_hash.update(chunk)
        
        # Compute and store hash of this chunk
        chunks.append(hashlib.sha256(chunk).digest())
    
    # Handle empty file case
    if not chunks:
        chunks = [hashlib.sha256(b'').digest()]
    
    return linear_hash.hexdigest(), bytes_to_hex(tree_hash(chunks))
