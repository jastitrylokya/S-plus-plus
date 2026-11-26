q = chr(34)

lines = ['cout << ' + q + 'Hello' + q + ';', 'cout ' + q + 'Guntur' + q + ';', 'coutt << ' + q + 'Hi' + q + ';']

has_error = False

for line_no, line in enumerate(lines, start=1):
    line = line.strip()
    if "coutt" in line:
        print(f"WHERE: Line {line_no} -> {line}")
        print(f"WHY: coutt spelling tappu")
        print(f"FIX: coutt ni cout ga marchu")
        print("---")
        has_error = True
        continue
    if "cout" not in line:
        print(f"WHERE: Line {line_no} -> {line}")
        print(f"WHY: cout marchipoyav")
        print(f"FIX: line start lo cout pettu")
        print("---")
        has_error = True
        continue
    if "<<" not in line:
        print(f"WHERE: Line {line_no} -> {line}")
        print(f"WHY: << marchipoyav")
        print(f"FIX: cout tarvata << pettu")
        print("---")
        has_error = True
        continue
    if line.count(q) == 1:
        print(f"WHERE: Line {line_no} -> {line}")
        print(f"WHY: quote marchipoyav")
        print(f"FIX: quote petti close chey")
        print("---")
        has_error = True
        continue
    if not line.endswith(";"):
        print(f"WHERE: Line {line_no} -> {line}")
        print(f"WHY: ; marchipoyav")
        print(f"FIX: {line}; ani rayi")
        print("---")
        has_error = True
        continue
    print(f"OUTPUT Line {line_no}: {line}")

if not has_error:
    print("S++ Check Done. No Errors.")
