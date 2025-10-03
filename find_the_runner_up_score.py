# HackerRank Python basic data types
# Find the Runner-Up Score!
# You are required to find the runner-up score. 
# You are given n scores. 
# Store them in a list and find the score of the runner-up.


if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())

    maximum = 0
    searched = 0

    for score in arr:
        if score > maximum:
            searched =  maximum
            maximum = score
        elif score > searched and score != maximum:
            searched = score 

print(searched)        


