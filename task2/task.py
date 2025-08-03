from collections import defaultdict
import csv



def getRelatedly(tree: dict, node: int, level: int = 1):
    relatedly = []
    
    for child in tree[node]:
        relatedly.append((child, level))
        relatedly.extend(getRelatedly(tree=tree, node=child, level=level+1))
    
    return relatedly


def main(var: str) -> str:
    var = var.strip()
    reader = csv.reader(var.splitlines())
    edges = [(int(u), int(v)) for u, v in reader]
    
    tree = defaultdict(list)
    reverse = defaultdict(list)
    
    for u, v in edges:
        tree[u].append(v)
        reverse[v].append(u)

    nodes = set(tree.keys()).union({v for _, v in edges})

    relationships = {i: [0, 0, 0, 0, 0] for i in nodes}

    for node in nodes:
        
        for child in tree[node]:
            relationships[node][0] += 1  
            relationships[child][1] += 1 

        descendants = getRelatedly(tree, node)
        for descendant, level in descendants:
            if level > 1:
                relationships[node][2] += 1
                relationships[descendant][3] += 1

        if reverse[node]:
            parent = reverse[node][0]
            siblings = [sibling for sibling in tree[parent] if sibling != node]
            relationships[node][4] += len(siblings)

    result = "\tA\tB\tC\tD\tE"
    k = 0
    
    for node in sorted(nodes):
        k += 1
        result += "\n" + f"{k}\t" +"\t".join(
            map(str, relationships[node])
        )

    return result

if __name__ == "__main__":
    
    input = """
        1,2
        1,3
        3,4
        3,5
    """  
    output = main(input)
    print(output)
