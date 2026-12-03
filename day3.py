with open('day3p1.txt', 'r', encoding='utf-8') as file:
    squares = 0
    points = set()
    for y, line in enumerate(file):
        for x, ch in enumerate(line.strip()):
            if ch == '#':
                points.add((x,y))
    s_points = sorted(points)
    for (x, y) in s_points:
        for (x2, y2) in s_points:
            if x2 <= x or y2 <= y:
                continue
            if x2 - x != y2 - y:   # squares!
                continue
            if (x2, y) not in points:
                continue
            if (x, y2) not in points:
                continue
            squares += 1
    print(f"{squares}")
    
    # part 2 - rotated squares
    # adds rotated squares, the 0 deg rotated squares are already counted
    accounted = set()
    for (x, y) in s_points:
        for (x2, y2) in s_points:
            if x2 <= x or y2 <= y:
                continue
            acc_x = x2 - x
            acc_y = y2 - y 
            #print(f"st: {x},{y}, cand: {x2},{y2}")
            if (x + acc_x + acc_y, y + acc_y - acc_x) not in points:
                #print(f"Rejecting R1 {x + acc_x + acc_y} {y + acc_y - acc_x}")
                continue
            if (x + acc_y, y - acc_x) not in points:
                #print("Rejecting R2")
                continue
            #print("OK")
            squares += 1
    print(f"{squares}")


