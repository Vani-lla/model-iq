class VectorUtil:
    def similarity(self, vector_1, vector_2):
        return np.dot(vector_1, vector_2) / (np.linalg.norm(vector_1) * np.linalg.norm(vector_2))

    def cosine_similarities(self, vector_1, vectors_all):
        return [self.similarity(vector_1, vector_2) for vector_2 in vectors_all]

    def n_similarity(self, vector_list_1, vector_list_2):
        return self.cosine_similarities(vector_list_1[0], vector_list_2)

    def compute_idf_weight_dict(self, total_num, number_dict):
        return {key: np.log((total_num + 1) / (value + 1)) for key, value in number_dict.items()}