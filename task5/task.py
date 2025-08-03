import json



def create_index_mapping(rankings: list) -> list:
    mapping = {}
    rank = 0
    
    for cluster in rankings:
        if isinstance(cluster, list):
            for element in cluster:
                mapping[element] = rank
        else:
            mapping[cluster] = rank
            
        rank += 1
        
    return mapping


def multiply(m1: list, m2: list, transpose: bool = False) -> list:
    dimension = len(m1)
    result = [[0] * dimension for _ in range(dimension)]

    if transpose:
        m1 = [[m1[row][col] for row in range(dimension)] for col in range(dimension)]
        m2 = [[m2[row][col] for row in range(dimension)] for col in range(dimension)]

    for row in range(dimension):
        for col in range(dimension):
            result[row][col] = m1[row][col] * m2[row][col]

    return result


def getRelationMatrix(mapping: list) -> list:
    size = len(mapping)
    matrix = [[0] * size for _ in range(size)]

    for row in range(size):
        for col in range(size):
            if mapping.get(row + 1, size) >= mapping.get(col + 1, size):
                matrix[row][col] = 1

    return matrix


def identifyConflict(matrix1, matrix2):
    core = []
    
    for row in range(len(matrix1)):
        for col in range(row + 1, len(matrix1[row])):
            if matrix1[row][col] + matrix2[row][col] == 0:
                core.append([row + 1, col + 1])
                
    return core


def main(input_ranking_a: str, input_ranking_b: str) -> str:
    rankingA = json.loads(input_ranking_a)
    rankingB = json.loads(input_ranking_b)

    relationA = getRelationMatrix(create_index_mapping(rankingA))
    relationB = getRelationMatrix(create_index_mapping(rankingB))

    combined = multiply(relationA, relationB)
    transposed = multiply(relationA, relationB, transpose=True)

    conflict = identifyConflict(combined, transposed)

    return json.dumps(conflict)


if __name__ == "__main__":
    a = "[1,[2,3],4,[5,6,7],8,9,10]"
    b = "[[1,2],[3,4,5],6,7,9,[8,10]]"
    
    res = main(a, b)
    
    print(res)