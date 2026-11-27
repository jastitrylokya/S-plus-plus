# S++ V2 - Created by Trylokya
# WHERE, WHY, HOW TO FIX - Error ni amma laaga chepthundi!

def s_plus_plus(code):
    lines = code.split("\n")
    
    for i, line in enumerate(lines, 1):
        line = line.strip()
        if not line:
            continue

        # 1. PRINT check
        if line.startswith("print"):
            if "(" not in line or ")" not in line:
                print(f"\n❌ S++ ERROR in Line {i}: {line}")
                print(f"📍 WHERE: Line {i} lo")
                print(f"❓ WHY: print ki () brackets ledu, anduke S++ ki ardham kaledu")
                print(f"✅ HOW TO FIX: Ila raayi -> print(\"Hello\")")
                return
            if line.count('"') % 2 != 0:
                print(f"\n❌ S++ ERROR in Line {i}: {line}")
                print(f"📍 WHERE: Line {i} lo")
                print(f"❓ WHY: \" mark open chesav kani close cheyaledu")
                print(f"✅ HOW TO FIX: Ila raayi -> print(\"Hello\")")
                return
            # Correct ayithe run chey
            try:
                text = line[line.find('"')+1 : line.rfind('"')]
                print(text)
            except:
                print(f"✅ Correct: {line}")

        # 2. SHOW / SAY check - nee style lo
        elif line.startswith("cheppu") or line.startswith("show"):
            print(f"👉 {line[6:]}")

        # 3. Teliyani command
        else:
            print(f"\n❌ S++ ERROR in Line {i}: {line}")
            print(f"📍 WHERE: Line {i} lo")
            print(f"❓ WHY: '{line.split()[0]}' ane command J++ ki teliyadu")
            print(f"✅ HOW TO FIX: print() use chey, Ex: print(\"Hi\")")
            return

    print("\n🎉 S++ : Super! Thappu ledu! Nuvvu perfect ga rasav!")

# --- TEST CHEY ---
print("--- S++ V2 Testing ---")
my_code = """print("Hello")
print(Hello)
"""
S_plus_plus(my_code)
