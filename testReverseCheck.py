def solution(text, ending):

    match = True
    endText = len(text) - 1

    for x in range(len(ending)-1, -1, -1):

        print(ending[x])

        if (ending[x] != text[endText]):

            match = False

        endText -= 1

    return match 

text = 'ddeeff'
ending = 'efff'
print(solution(text, ending))
