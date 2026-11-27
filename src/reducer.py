import sys
current_store = None
total = 0.0
for line in sys.stdin:
    parts = line.rstrip("\n").split("\t")
    if len(parts) != 2:
        continue
    store = parts[0] 
    try:
        cost = float(parts[1])
    except ValueError:
        continue


    if current_store == store:
        total = total + cost
    else:
        if current_store is not None:
            sys.stdout.write("%s\t%.2f\n" % (current_store, total))
        current_store = store
        total = cost

if current_store is not None:
    sys.stdout.write("%s\t%.2f\n" % (current_store, total))