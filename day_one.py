def get_input():
    combination = []
    with open("day_one.input.txt", "r") as file:
        for line in file: 
            combination.append(line[:-1])
    return combination
    file.close()

def find_password(combination):
    counter = 0
    index = 50
    for rotation in combination:
        direction = rotation[0]
        if(direction == "L"):
             index -=  int(rotation[1:])
        else:
             index +=  int(rotation[1:])
        index = index % 100
        if(index == 0):
            counter += 1
        print(index)
    return counter 

test_combination = [
'L68',
'L30',
'R48',
'L5',
'R60',
'L55',
'L1',
'L99',
'R14',
'L82'
]

combination = get_input()
res = find_password(combination)
print(str(res))
