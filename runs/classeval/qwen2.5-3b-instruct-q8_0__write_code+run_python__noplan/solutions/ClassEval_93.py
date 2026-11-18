class VectorUtil:
    @staticmethod
    def similarity(vector_1, vector_2):
        return dot(vector_1, vector_2) / (dot(vector_1, vector_1) ** 0.5 * dot(vector_2, vector_2) ** 0.5)

    @staticmethod
    def cosine_similarities(vector_1, vectors_all):
        return [VectorUtil.similarity(vector_1, vector) for vector in vectors_all]

    @staticmethod
    def n_similarity(vector_list_1, vector_list_2):
        return dot(matutils.unitvec(vector_list_1[0]), matutils.unitvec(vector_list_2[0]))
        for vector_1 in vector_list_1:
            for vector_2 in vector_list_2:
                n_similarity += dot(matutils.unitvec(vector_1), matutils.unitvec(vector_2))
        return n_similarity / len(vector_list_1) / len(vector_list_2)

    @staticmethod
    def compute_idf_weight_dict(total_num, number_dict):
        return {key: np.log((total_num + 1) / (value + 1)) for key, value in number_dict.items()}
