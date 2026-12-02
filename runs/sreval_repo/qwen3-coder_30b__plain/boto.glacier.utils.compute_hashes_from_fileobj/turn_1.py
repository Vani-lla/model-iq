def compute_hashes_from_fileobj(fileobj, chunk_size=1024 * 1024):
    """
    Compute the linear and tree hash values of a file-like object.
    
    :param fileobj: A file-like object that supports read()
    :param chunk_size: The size of chunks to read at a time (default: 1MB)
    :return: A tuple of (linear_hash, tree_hash) where both are hex strings
    """
    # Read the entire file into memory
    file_content = fileobj.read()
    
    # Compute linear hash (SHA256 of entire file)
    linear_hash = hashlib.sha256(file_content).hexdigest()
    
    # Compute tree hash
    # First, get hashes of each chunk
    chunk_hashes_list = chunk_hashes(file_content, chunk_size)
    
    # Then compute the tree hash
    tree_hash_digest = tree_hash(chunk_hashes_list)
    tree_hash = binascii.hexlify(tree_hash_digest).decode('utf-8')
    
    return (linear_hash, tree_hash)
