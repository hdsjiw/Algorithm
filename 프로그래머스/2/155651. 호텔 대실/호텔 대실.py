import heapq

def solution(book_time):
    def to_minutes(time):
        h, m = map(int, time.split(":"))
        return h * 60 + m

    # 1. 시간 변환 및 청소 시간 반영
    bookings = [
        (to_minutes(start), to_minutes(end) + 10)
        for start, end in book_time
    ]

    # 2. 입실 시간 기준 정렬
    bookings.sort()

    # 3. 최소 힙 초기화
    heap = []

    for start, end in bookings:

        # 재사용 가능한 객실이 있는 경우
        if heap and heap[0] <= start:
            heapq.heappop(heap)

        # 객실의 새로운 사용 가능 시간 저장
        heapq.heappush(heap, end)

    return len(heap)