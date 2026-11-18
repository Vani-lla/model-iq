class VectorUtil:
    
    @staticmethod
    def similarity(vector_1, vector_2):
        
        # Compute the dot product of vector_1 and vector_2
        dot_product = dot(vector_1, vector_2)
        
        # Compute the magnitude of vector_1 and vector_2
        magnitude_vector_1 = np.linalg.norm(vector_1)
        magnitude_vector_2 = np.linalg.norm(vector_2)
        
        # Compute the cosine similarity
        cosine_similarity = dot_product / (magnitude_vector_1 * magnitude_vector_2)
        
        return cosine_similarity
    
    @staticmethod
    def cosine_similarities(vector_1, vectors_all):
        
        # Compute cosine similarity for each vector in vectors_all
        similarities = [VectorUtil.similarity(vector_1, vector) for vector in vectors_all]
        
        return similarities
    
    @staticmethod
    def n_similarity(vector_list_1, vector_list_2):
        
        # Compute cosine similarity for each pair of vectors
        similarities = [VectorUtil.cosine_similarities(vector_1, vector_list_2) for vector_1 in vector_list_1]
        
        # Stack the similarities to get a 2D array
        similarities_2d = np.stack(similarities)
        
        return similarities_2d
    
    @staticmethod
    def compute_idf_weight_dict(total_num, number_dict):
        
        # Calculate log(total_num + 1 / count + 1) for each count in number_dict
        idf_weights = {key: np.log(total_num + 1 / count + 1) for key, count in number_dict.items()}
        
        return idf_weights
    }
