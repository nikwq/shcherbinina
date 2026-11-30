with open('shcherbinina_У-263_vvod.txt', 'r', encoding='utf-8') as f:
    N = int(f.readline())

    A = []
    for i in range(N):
        st_str = f.readline().split()
        st = []
        for x in st_str:
            st.append(int(x))
        A.append(st)

T = [[0] * N for _ in range(N)]
for i in range(N):
    for j in range(N):
        T[j][i] = A[i][j]

with open('shcherbinina_У-263_vivod.txt', 'w', encoding='utf-8') as f:
    f.write('Исходная матрица:\n')
    for i in range(N):
        for j in range(N):
            f.write(str(A[i][j]) + ' ')
        f.write('\n')

    f.write('\nТранспонированная матрица:\n')
    for i in range(N):
        for j in range(N):
            f.write(str(T[i][j]) + ' ')
        f.write('\n')