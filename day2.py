with open('day2p1.txt', 'r', encoding='utf-8') as file:
    # part 1
    waypts = { 'r': 0,
               'o': 1,
               'y': 2,
               'g': 3,
               'b': 4,
               'v': 5}
    for line in file:
        program = line.strip()
        pos = 0
        total_dist = 0
        for p in program:
            dist = waypts[p] - pos
            if dist <= 0:
                dist += 6                
            total_dist += dist
            pos = waypts[p]
        print(total_dist)
        break
# part 2


with open('day2p1.txt', 'r', encoding='utf-8') as file:
    for line in file:
        stats = [0, 0, 0, 0, 0, 0]
        program = line.strip()
        for p in program:
            stats[waypts[p]] += 1
        print(stats)
        size = len(program)
        total_dist = 0
        pos = waypts['r']
        while size > 0:
            dist = 6
            while stats[pos] == 0:
                dist -= 1
                pos = (pos - 1) % 6
            total_dist += dist + (stats[pos]-1)*6
            size -= stats[pos]
            stats[pos] = 0
        print(total_dist)
        
