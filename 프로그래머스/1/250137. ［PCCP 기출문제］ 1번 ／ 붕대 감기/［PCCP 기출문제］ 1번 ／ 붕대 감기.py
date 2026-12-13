def solution(bandage, health, attacks):
    t, x, y = bandage

    hp = health
    success = 0

    attack_dict = dict(attacks)
    last_time = attacks[-1][0]

    for time in range(1, last_time + 1):

        # 공격받는 경우
        if time in attack_dict:
            hp -= attack_dict[time]
            success = 0

            if hp <= 0:
                return -1

        # 공격받지 않는 경우
        else:
            hp += x
            success += 1

            # 연속 붕대 감기 성공
            if success == t:
                hp += y
                success = 0

            # 최대 체력 제한
            hp = min(hp, health)

    return hp