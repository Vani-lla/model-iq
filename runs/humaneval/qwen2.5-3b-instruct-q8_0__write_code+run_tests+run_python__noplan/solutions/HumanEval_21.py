def rescale_to_unit(numbers: List[float]) -> List[float]:
    import numpy as np
    min_num = min(numbers)
    max_num = max(numbers)
    transformed = [(x - min_num) / (max_num - min_num) for x in numbers]
    return transformed
