def solution(n, w, num):
    rows = (n + w - 1) // w
    boxes = [[0] * w for _ in range(rows)]

    for i in range(1, n + 1):
        row = (i - 1) // w
        col = (i - 1) % w

        # 홀수 층이면 방향 반전
        if row % 2 == 1:
            col = w - 1 - col

        boxes[row][col] = i

        # 목표 상자의 위치 저장
        if i == num:
            target_row = row
            target_col = col

    answer = 0

    # 목표 상자부터 위쪽으로 탐색
    for row in range(target_row, rows):
        if boxes[row][target_col] != 0:
            answer += 1

    return answer