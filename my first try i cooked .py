F1={"Mercedes":"Kimmy Antonali","mercedes":"George Russel","Rebull":"Max Verstappen"}
print(F1)
F1["Mclaren"]=["Lando Norris"]
print(F1)
del(F1["Rebull"])
print(F1)
if "Mercedes" in F1:
    print("yes")
else:
    print("NOPE!!!!!!!")
print(F1)
print(F1["Mercedes"])