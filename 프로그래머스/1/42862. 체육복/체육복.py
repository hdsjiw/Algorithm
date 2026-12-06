def solution(n, lost, reserve):
    real_lost = set(lost) - set(reserve)
    real_reserve = set(reserve) - set(lost)

    for student in sorted(real_lost):
        if student - 1 in real_reserve:
            real_reserve.remove(student - 1)
            real_lost.remove(student)

        elif student + 1 in real_reserve:
            real_reserve.remove(student + 1)
            real_lost.remove(student)

    return n - len(real_lost)