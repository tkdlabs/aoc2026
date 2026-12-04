def is_length_ok(length, candidate):
    # print(f"Considering {length} length for {candidate}")
    for i in range(length):
      cur = '?'
      j = 0
      while i+length*j < len(candidate):
        if cur == '?':
            cur = candidate[i+length*j]
        elif candidate[i+length*j] != '?' and cur != candidate[i+length*j]:
            # print(f"Reject because {cur} != {candidate[i+length*j]}, for {i} at {i+length*j}")
            return False
        j += 1
    return True

with open('day4p1.txt', 'r', encoding='utf-8') as file:
    total = 0
    part2 = ""
    for line in file:
        chars = line.strip()
        part2 += chars
        # print(f"Considering {chars}")
        for i in range(1, len(chars)+1):
            if is_length_ok(i, chars):
                print(f"Found {i} solution for {chars}")
                total += i
                break
    print(f"Total cost {total}")

    ## Part 2
    for i in range(1, len(part2)+1):
        if is_length_ok(i, part2):
            print(f"Found {i} solution for [part2..]")
            break


