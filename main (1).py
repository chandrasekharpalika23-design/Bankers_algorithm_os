#Taking inputs of no of processes and resources and printing them
while True:
    try:
        n = int(input("\nno of processes: "))
        m = int(input("no of resources: "))
        if n <= 0 or m <= 0:
            print("Please enter positive integers for processes and resources.")
            continue
        break
    except ValueError:
        print("Invalid input. Please enter integer values.")

mA =[chr(ord('A')+i) for i in range(m)]
nA = [f"P{i}"for i in range(n)]
print(f"\n{mA}\n")
print(f"{nA}\n")
#Taking inputs of no of instances for each resource
no_instances= []
for j in range(len(mA)):
    while True:
        try:
            instances = int(input(f"Enter no of instances for resource {mA[j]}: ")) 
            if instances<=0:
                print("Please enter a positive integer.")
                continue
            break
        except ValueError:
            print("Invalid input. Please enter an integer value.")
    
    
    no_instances.append(instances)
print("\n",no_instances)
#printing available instances of each resource
Available = dict(zip(mA,no_instances))
print("no of instances for each resources is:")
print(f"{Available}\n")
#Taking inputs of max values for each process and resource and printing them in tabular form
print("Enter max values:\n")
maxi = {r:{c:0 for c in mA} for r in nA}
for r in nA:
    for c in mA:
        while True:
            try:
                val = int(input(f"Enter value for {r}-{c}: "))
                if val <= Available[c] and val >= 0:
                    maxi[r][c] = val
                    break
                else:
                    print(f"Error: Max value exceeds available instances of {c}. Please re-enter.")
            except ValueError:
                print("Invalid input. Please enter an integer value.")

print("\nMax Table:\n")

print(f"{' ':<5}",end="")
for c in mA:
    print(f"{c:<5}",end="")
print()
for r in nA:
    print(f"{r:<5}",end="")
    for c in mA:
        print(f"{maxi[r][c]:<5}",end="")
    print()
print("\nEnter alloc values:\n")
alloc = {r:{c:0 for c in mA} for r in nA}
for r in nA:
    for c in mA:
        while True:
            try:
                 value = int(input(f"Enter value for {r}-{c}: "))
                 if value <=Available[c] and value >=0:
                    alloc[r][c] = value
                    Available[c] -= value
                    break
                
                 else:
                    print(f"Error: Allocated value exceeds available instances of {c}. Please re-enter.")
            except ValueError:
                
                print("Invalid input. Please enter an integer value.")
print("\nAllocation table:\n")
print(f"{' ':<5}",end="")
for c in mA:
    print(f"{c:<5}",end="")
print()

for r in nA:
    print(f"{r:<5}",end="")
    for c in mA:
        print(f"{alloc[r][c]:<5}",end="")
    print()


print(f"\navailable instances: {Available}\n")
    
print("\n Need Table:\n")
Need = {}
for i in nA:
    Need[i]={}
    for j in mA:
        Need[i][j] = maxi[i][j] - alloc[i][j]
print(f"{' ':<5}",end="")
for c in mA:
    print(f"{c:<5}",end="")
print()

for r in nA:
    print(f"{r:<5}",end="")
    for c in mA:
        print(f"{Need[r][c]:<5}",end="")
    print()

safe_sequence =[]

finished ={p:False for p in nA}

while len(safe_sequence)<n:
    allocated_in_this_round = False
    for process in nA:
        if not finished[process]:
            if all(Available[res]>=Need[process][res] for res in mA):
                for res in mA:
                    Available[res]+=alloc[process][res]
                safe_sequence.append(process)
                finished[process] = True
                print(f"\nProcess {process} has been allocated resources and finished.")
                print(f"Available instances after allocating to {process}: {Available}")
                print(safe_sequence)
                allocated_in_this_round =True
    if not allocated_in_this_round:
        break
    
if len(safe_sequence) == n:
    print("\nSystem in SAFE state.\n")
    print(safe_sequence)
else:
    print("\nSytem is NOT in safe state.No safe sequence exists")
    
        








