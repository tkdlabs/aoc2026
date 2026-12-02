with open('day1p1.txt', 'r') as file:
    stats = {}
    for line in file:
        elem = int(line.strip())
        if elem in stats:
          stats[elem] += 1
        else:
          stats[elem] = 1
    # Part 1 - most common
    product = 1
    for i, (k, v) in enumerate(sorted(stats.items(), key=lambda i : i[1], reverse=True)):
        product *= k
        print(f"{k} {product}")
        if i == 2:
           print(product)
           break        
    # Part 2 - least common
    product = 1
    for i, (k, v) in enumerate(sorted(stats.items(), key=lambda i : i[1], reverse=False)):
        product *= k
        print(f"{k} {product}")
        if i == 2:
           print(product)
           break        
 
