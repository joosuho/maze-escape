
import turtle

# ==================================
# MAZE ESCAPE - Turtle Graphics Game
# ==================================

# 화면 설정
screen = turtle.Screen()
screen.title("MAZE ESCAPE - 미로 탈출 게임")
screen.bgcolor("#202938")
screen.setup(width=700, height=700)
screen.tracer(0)

# 게임 설정
TILE = 40
START_SCORE = 30

# 미로
# 1 = 벽, 0 = 길, 2 = 출구
maze = [
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 1, 1, 0, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 1, 0, 0, 0, 1],
    [1, 0, 1, 1, 1, 1, 1, 0, 1, 1, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 1, 0, 1],
    [1, 1, 1, 1, 1, 0, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 1, 0, 0, 0, 0, 0, 1],
    [1, 0, 1, 0, 1, 1, 1, 1, 1, 0, 1],
    [1, 0, 0, 0, 0, 0, 0, 0, 0, 2, 1],
    [1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
]

ROWS = len(maze)
COLS = len(maze[0])

# 화면 중앙에 미로 배치
OFFSET_X = -(COLS * TILE) / 2
OFFSET_Y = (ROWS * TILE) / 2

# 펜 설정
pen = turtle.Turtle()
pen.speed(0)
pen.penup()
pen.hideturtle()

# 플레이어 설정
player = turtle.Turtle()
player.shape("circle")
player.color("#39A9FF")
player.penup()
player.speed(0)

# 정보 표시
info = turtle.Turtle()
info.hideturtle()
info.penup()
info.color("white")

# 게임 상태
player_row = 1
player_col = 1
score = START_SCORE
game_over = False

# 좌표 계산
def get_position(row, col):
    x = OFFSET_X + col * TILE + TILE / 2
    y = OFFSET_Y - row * TILE - TILE / 2
    return x, y

# 미로 그리기
def draw_maze():
    pen.clear()

    for row in range(ROWS):
        for col in range(COLS):
            x, y = get_position(row, col)

            if maze[row][col] == 1:
                pen.goto(x - TILE / 2, y - TILE / 2)
                pen.color("#607D8B")
                pen.begin_fill()

                for _ in range(4):
                    pen.forward(TILE)
                    pen.left(90)

                pen.end_fill()

            elif maze[row][col] == 2:
                pen.goto(x, y)
                pen.dot(28, "#4CAF50")

# 플레이어 위치 업데이트
def update_player():
    x, y = get_position(player_row, player_col)
    player.goto(x, y)

# 점수 표시
def show_score():
    info.clear()
    info.goto(-210, 250)
    info.write(
        f" SCORE: {score} ",
        font=("Arial", 18, "bold")
    )

    info.goto(-210, -290)
    info.write(
        "Arrow Keys: Move     R: Restart",
        font=("Arial", 12, "normal")
    )

# 게임 종료 메시지
def show_message(message):
    info.goto(-130, 0)
    info.color("#FFD54F")
    info.write(
        message,
        font=("Arial", 22, "bold")
    )

# 이동 처리
def move_player(row_change, col_change):
    global player_row, player_col, score, game_over

    if game_over:
        return

    new_row = player_row + row_change
    new_col = player_col + col_change

    # 미로 범위 확인
    if not (0 <= new_row < ROWS and
            0 <= new_col < COLS):
        return

    # 벽 확인
    if maze[new_row][new_col] == 1:
        return

    # 이동
    player_row = new_row
    player_col = new_col

    # 점수 감소
    score -= 1

    update_player()
    show_score()

    # 출구 도착
    if maze[player_row][player_col] == 2:
        game_over = True
        show_message("YOU WIN!  R: Restart")

    # 점수 소진
    elif score <= 0:
        game_over = True
        show_message("GAME OVER!  R: Restart")

    screen.update()

# 방향키 함수
def move_up():
    move_player(-1, 0)

def move_down():
    move_player(1, 0)

def move_left():
    move_player(0, -1)

def move_right():
    move_player(0, 1)

# 게임 재시작
def restart():
    global player_row, player_col, score, game_over

    player_row = 1
    player_col = 1
    score = START_SCORE
    game_over = False

    info.clear()
    info.color("white")

    draw_maze()
    update_player()
    show_score()

    screen.update()

# 키보드 연결
screen.listen()

screen.onkey(move_up, "Up")
screen.onkey(move_down, "Down")
screen.onkey(move_left, "Left")
screen.onkey(move_right, "Right")
screen.onkey(restart, "r")
screen.onkey(restart, "R")

# 게임 시작
draw_maze()
update_player()
show_score()

screen.update()
screen.mainloop()
