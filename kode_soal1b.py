def interpolation_search(A, K):
    i, j = 0, len(A) - 1
    while i <= j and A[i] <= K <= A[j]:
        if A[i] == A[j]:
            return i if A[i] == K else -1

        mid = i + (j - i) * (K - A[i]) // (A[j] - A[i])

        if A[mid] == K:
            return mid
        elif A[mid] < K:
            i = mid + 1
        else:
            j = mid - 1
    return -1

P =  [12, 19, 27, 33, 41, 48, 56, 62, 70, 77, 85, 93]
Q = [2, 3, 5, 6, 8, 9, 11, 12, 14, 15, 17, 2048]
tests = [("P", P, 56, 6),      # K_P = 56 (indeks 0-based: 6; 1-based: 7)
        ("Q", Q, 15, 9),      # K_Q = 15 (indeks 0-based: 9; 1-based: 10)
        ("P", P, 50, -1),     # Tidak ada di dalam rentang P
        ("P", P, 120, -1),    # Di atas batas maksimum P (uji bug IndexError)
        ("Q", Q, 10, -1),     # Tidak ada di dalam rentang Q
        ("Single", [10], 10, 0),  # Uji bug ZeroDivisionError (A[i] == A[j])]
]


for name, A, K, expected in tests:
    result = interpolation_search(A, K)
    assert result == expected, f"Test {name} failed: expected {expected}, got {result}"
    print(f"Test {name} passed: expected {expected}, got {result}")
