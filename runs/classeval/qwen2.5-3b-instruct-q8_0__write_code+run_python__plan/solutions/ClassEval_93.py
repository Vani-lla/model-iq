class VectorUtil:
    def similarity(self, vector_1, vector_2):
        return dot(vector_1, vector_2) / (norm(vector_1) * norm(vector_2))

    def cosine_similarities(self, vector_1, vectors_all):
        return [self.similarity(vector_1, vector_2) for vector_2 in vectors_all]

    def n_similarity(self, vector_list_1, vector_list_2):
        return dot(array(vector_list_1), array(vector_list_2).T) / (norm(array(vector_list_1)) * norm(array(vector_list_2)))

    def compute_idf_weight_dict(self, total_num, number_dict):
        return {key: np.log((total_num + 1) / (value + 1)) for key, value in number_dict.items()}