def solution(s):
    answer = 0
    same = 0
    different = 0

    for c in s:
        if same == 0 and different == 0:
            x = c

        if c == x:
            same += 1
        else:
            different += 1

        if same == different:
            answer += 1
            same = 0
            different = 0

    if same != different:
        answer += 1

    return answer