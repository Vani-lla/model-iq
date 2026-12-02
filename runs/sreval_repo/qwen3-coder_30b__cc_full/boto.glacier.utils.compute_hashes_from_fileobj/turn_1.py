def compute_hashes_from_fileobj(fileobj, chunk_size=1024 * 1024):
    """
    Compute the linear and tree hash values of a file-like object.

    :type fileobj: file-like object
    :param fileobj: The file-like object to compute hashes for

    :type chunk_size: int
    :param chunk_size: The size of chunks to read from the file (default 1MB)

    :rtype: tuple
    :return: A tuple containing (linear_hash, tree_hash) where:
             - linear_hash is the SHA256 hash of the entire file
             - tree_hash is the tree hash computed from 1MB chunks
    """
    # Read the entire file into memory to compute linear hash
    file_content = fileobj.read()

    # Compute linear hash (SHA256 of entire file)
    linear_hash = hashlib.sha256(file_content).digest()

    # Compute tree hash from chunks
    chunk_hashes_list = chunk_hashes(file_content, chunk_size)
    tree_hash_value = tree_hash(chunk_hashes_list)

    return (linear_hash, tree_hash_value)
