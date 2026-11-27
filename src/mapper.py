import sys

from narwhals import Date
for line in sys.stdin:
    fields=line.rstrip("\n").split("\t")
    if len(fields) !=6 :
        continue
    store = fields[2].strip()
    try:
        cost = float(fields[4].strip())
    except ValueError:
        continue
    
    sys.stdout.write("%s\t%s\n" % (store, cost))