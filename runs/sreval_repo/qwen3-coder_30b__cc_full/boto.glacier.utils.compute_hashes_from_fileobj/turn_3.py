def compute_hashes_from_fileobj(fileobj, chunk_size=1024 * 1024):
    """
    Compute the linear and tree hash values of a file-like object.

    :type fileobj: file-like object
    :param fileobj: The file-like object to compute hashes for

    :type chunk_size: int
    :param chunk_size: The size of chunks to read from the file (default 1MB)

    :rtype: tuple
    :return: A tuple containing (linear_hash, tree_hash) where:
             - linear_hash is the SHA256 hash of the entire file (hex string)
             - tree_hash is the tree hash computed from 1MB chunks (hex string)
    """
    # Initialize hashes
    linear_hash = hashlib.sha256()
    chunk_hashes_list = []

    # Read file in chunks and compute both hashes
    while True:
        chunk = fileobj.read(chunk_size)
        if not chunk:
            break

        # Update linear hash with this chunk
        linear_hash.update(chunk)

        # Compute and store chunk hash
        chunk_hashes_list.append(hashlib.sha256(chunk).digest())

    # Handle empty file case
    if not chunk_hashes_list:
        chunk_hashes_list = [hashlib.sha256(b'').digest()]

    # Compute tree hash from chunk hashes
    tree_hash_value = tree_hash(chunk_hashes_list)

    # Return both as hexadecimal strings
    return (linear_hash.hexdigest(), bytes_to_hex(tree_hash_value).decode('ascii'))
