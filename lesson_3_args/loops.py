for i in range(1,10):
    if i%3==0:
        break
    print(i)
else:
    print("Loop completed with break")

print("================")

for i in range(1,10):
    if i%3==0:
        continue
    print(i)
else:
    print("Loop completed without break")
