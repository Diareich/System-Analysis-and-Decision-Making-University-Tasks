import numpy as np
import json



def interpolate(x: float, points: list) -> float:
    for i in range(len(points) - 1):
        x1, y1 = points[i]
        x2, y2 = points[i + 1]
        
        if x1 == x2:
            return y1
        
        if x1 <= x <= x2:      
            return y1 + (y2 - y1) * (x - x1) / (x2 - x1)
        
    return 0

def getMembership(value: float, fuzzySets: list) -> dict:
    return {term["id"]: interpolate(value, term["points"]) for term in fuzzySets}

def applyRules(t: dict, heating: dict, mapping: dict) -> float:
    result = {i: 0 for i in heating}

    for term, heat in mapping:
        if term in t:
            val = t[term]
            result[heat] = max(result[heat], val)
    
    return result 


def task(t: str, heat: str, rules: str, current: float) -> float:
    temperature = json.loads(t.strip())["температура"]
    heating = json.loads(heat.strip())["температура"]
    rules = json.loads(rules.strip())
    
    temp = getMembership(current, temperature)
    heatT = getMembership(current, heating)
    
    result = applyRules(temp, heatT, rules)
    
    numenator = 0
    denumenator = 0
    
    for h in heating:
        id = h["id"]
        
        m = result[id]
        
        if m <= 0:
            continue
        
        for i in range(len(h["points"]) - 1):
            x1, y1 = h['points'][i]
            x2, y2 = h['points'][i+1]
            
            x = np.linspace(x1, x2, 100)
            y = np.minimum(
                np.interp(x, [x1, x2], [y1, y2]),
                m
            )
            
            numenator += np.sum(x * y)
            denumenator += np.sum(y)
    
    return numenator / denumenator if denumenator != 0 else 0


if __name__ == "__main__":

    t = '''
    {
        "температура": [
            {
                "id": "холодно",
                "points": [
                    [0,1],
                    [18,1],
                    [22,0],
                    [50,0]
                ]
            },
            {
                "id": "комфортно",
                "points": [
                    [18,0],
                    [22,1],
                    [24,1],
                    [26,0]
                ]
            },
            {
                "id": "жарко",
                "points": [
                    [0,0],
                    [24,0],
                    [26,1],
                    [50,1]
                ]
            }
        ]
    }
    '''

    heat = '''
    {
        "температура": [
            {
                "id": "слабый",
                "points": [
                    [0,0],
                    [0,1],
                    [5,1],
                    [8,0]
                ]
            },
            {
                "id": "умеренный",
                "points": [
                    [5,0],
                    [8,1],
                    [13,1],
                    [16,0]
                ]
            },
            {
                "id": "интенсивный",
                "points": [
                    [13,0],
                    [18,1],
                    [23,1],
                    [26,0]
                ]
            }
        ]
    }
    '''

    rules = '''
    [
        ["холодно", "интенсивный"],
        ["комфортно", "умеренный"],
        ["жарко", "слабый"]
    ]
    '''

    current = 20

    result = task(t, heat, rules, current)
    print(f"Значения оптимального управления: {result}")