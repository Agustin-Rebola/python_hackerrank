# HackerRank Python basic data types
# Nested Lists
# Given the names and grades for each student in a class of  students, 
# store them in a nested list 
# and print the name(s) of any student(s) having the second lowest grade.

if __name__ == '__main__':
    students = []
    for _ in range(int(input())):
        name = input()
        score = float(input())
        students.append([name,score])

    # Sort both lists by s[1] "score"
    scores = sorted({s[1] for s in students})
    second_lowest = scores[1]   #assign second loest score by checking the index 1

    #adds to name list the names with a score equal to s[1] 
    name = [s[0] for s in students if s[1] == second_lowest]

    for name in sorted(name):
        print(name)




