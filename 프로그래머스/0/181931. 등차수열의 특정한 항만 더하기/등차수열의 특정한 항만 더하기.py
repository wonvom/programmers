def solution(a, d, included):
    answer = 0
    first = 0
    for i in range(len(included)):
        first = a + d*i
        if included[i] == True:
            answer += first
    return answer