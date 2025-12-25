def max_index_column(matrix, col):
    max_idx = 0
    for i in range(len(matrix)):
        if matrix[i][col] > matrix[max_idx][col]:
            max_idx = i
    return max_idx
def min_index_column(matrix, col):
    min_idx = 0
    for i in range(len(matrix)):
        if matrix[i][col] < matrix[min_idx][col]:
            min_idx = i
    return min_idx
def swap_min_max(matrix):
    rows = len(matrix)
    cols = len(matrix[0])
    for col in range(cols):
        max_i = max_index_column(matrix, col)
        min_i = min_index_column(matrix, col)
        matrix[max_i][col], matrix[min_i][col] = matrix[min_i][col], matrix[max_i][col]
    return matrix
def main():
    print("=== Програма: Обмін мінімального та максимального елемента в стовпцях масиву ===")
    while True:
        try:
            n = int(input("Введіть кількість рядків: "))
            m = int(input("Введіть кількість стовпців: "))
            if n > 0 and m > 0:
                break
            else:
                print("Кількість рядків і стовпців має бути додатною.")
        except ValueError:
            print("Помилка: введіть ціле число.")
    matrix = []
    print(f"\nВведіть елементи масиву по {m} чисел у рядку, розділяючи пробілом:")
    for i in range(n):
        while True:
            try:
                row = list(map(int, input(f"Рядок {i+1}: ").split()))
                if len(row) == m:
                    matrix.append(row)
                    break
                else:
                    print(f"Помилка: рядок має містити {m} елементів. Спробуйте ще раз.")
            except ValueError:
                print("Помилка: введіть лише цілі числа, розділені пробілом.")
    result = swap_min_max(matrix)
    print("\nМасив після обміну мінімального та максимального елемента в кожному стовпці:")
    for row in result:
        print(row)
    input("\nНатисніть Enter, щоб завершити програму...")

if __name__ == "__main__":
    main()
