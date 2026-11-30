def solution(a, b, c):
    a1 = (a + b + c)
    a2 = a1*(a**2 + b**2 + c**2)
    a3 = a2*(a**3 + b**3 + c**3)
    if a ==  b == c :
        answer = a3
    elif a != b and b != c and a != c :
        answer = a1
    else:
        answer = a2
    return answer
