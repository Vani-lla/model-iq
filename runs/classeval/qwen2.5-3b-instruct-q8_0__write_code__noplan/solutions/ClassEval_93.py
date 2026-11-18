class VectorUtil:
    @staticmethod
    def similarity(vector_1, vector_2):
        return np.dot(vector_1, vector_2) / (np.linalg.norm(vector_1) * np.linalg.norm(vector_2))

    @staticmethod
    def cosine_similarities(vector_1, vectors_all):
        norms = np.linalg.norm(vectors_all, axis=1)
        norms = np.expand_dims(norms, axis=1)
        vectors_all_normalized = vectors_all / norms
        return dot(vectors_all_normalized, np.expand_dims(vector_1, axis=1))

    @staticmethod
    def n_similarity(vector_list_1, vector_list_2):
        vectors_all = np.vstack(vector_list_1 + vector_list_2)
        norms = np.linalg.norm(vectors_all, axis=1)
        norms = np.expand_dims(norms, axis=1)
        vectors_all_normalized = vectors_all / norms
        return dot(vectors_all_normalized[:len(vector_list_1)], np.expand_dims(vectors_all_normalized[len(vector_list_1):], axis=1))

    @staticmethod
    def compute_idf_weight_dict(total_num, number_dict):
        idf_weights = {key: np.log((total_num + 1) / (value + 1)) for key, value in number_dict.items()}
        return idf_weights