marks = {
    "Neeraj":60,
    "labh":50,
    "chitrang":60
}

print(marks.items()) #return all key and values 

print(marks.keys())
print(marks.values())

marks.update({"Neeraj": 70}) #update value of neeraj
print(marks)

print(marks.get("Neeraj"))