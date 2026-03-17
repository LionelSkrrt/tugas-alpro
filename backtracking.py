import time
import os

def print_board(board, n):
    
    os.system('cls' if os.name == 'nt' else 'clear')
    print(f"--- Visualisasi N-Queen (N={n}) ---")
    for row in board:
        print(" ".join(row))
    print("-" * (n * 2))
    time.sleep(0.3) 

def is_safe(board, row, col, n):
   
    
    for i in range(col):
        if board[row][i] == 'Q':
            return False

    
    for i, j in zip(range(row, -1, -1), range(col, -1, -1)):
        if board[i][j] == 'Q':
            return False

    
    for i, j in zip(range(row, n, 1), range(col, -1, -1)):
        if board[i][j] == 'Q':
            return False

    return True

def solve_n_queens(board, col, n):
    
    
    if col >= n:
        return True

    
    for i in range(n):
        if is_safe(board, i, col, n):
            board[i][col] = 'Q'  
            print_board(board, n)

            if solve_n_queens(board, col + 1, n):
                return True

            
            board[i][col] = '.'
            print_board(board, n)

    return False

def main():
    n = 4  
    board = [['.' for _ in range(n)] for _ in range(n)]

    if not solve_n_queens(board, 0, n):
        print("Solusi tidak ditemukan.")
    else:
        print("Solusi Akhir Ditemukan!")
        print_board(board, n)

if __name__ == "__main__":
    main()