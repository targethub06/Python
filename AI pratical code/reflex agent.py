envi = {
    "A":"Clean",
    "B":"Dirty"
        }
loc = "A"
step=0
print("Moving to location:",loc)
if(envi[loc]=="Dirty"):
    print("action:Cleaning required")
    envi[loc]="clean"
    step+=1
else:
    print("no cleaning required")
print("Environment after cleaning:",envi)
loc="B"
print("Moving to Location:",loc)
if(envi[loc]=="Dirty"):
    print("Action:Cleaning required")
    envi[loc]="clean"
    step+=1
print("Environment after cleaning:",envi)
