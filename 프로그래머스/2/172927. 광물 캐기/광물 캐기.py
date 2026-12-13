def solution(picks, minerals):
    answer = 0
    picks = picks[:]

    # 1. 채굴 가능한 광물만 남기기
    minerals = minerals[:sum(picks) * 5]

    groups = []

    # 2. 광물을 5개씩 그룹으로 분리
    for i in range(0, len(minerals), 5):
        group = minerals[i:i + 5]

        dia = group.count("diamond")
        iron = group.count("iron")
        stone = group.count("stone")

        # 3. 곡괭이별 피로도 계산
        groups.append([
            dia + iron + stone,
            dia * 5 + iron + stone,
            dia * 25 + iron * 5 + stone
        ])

    # 4. 돌 곡괭이 피로도 기준 내림차순 정렬
    groups.sort(key=lambda x: x[2], reverse=True)

    # 5. 좋은 곡괭이부터 배정
    for group in groups:
        for i in range(3):
            if picks[i] > 0:
                answer += group[i]
                picks[i] -= 1
                break

    return answer