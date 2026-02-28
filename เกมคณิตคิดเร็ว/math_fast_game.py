import pygame
import random
import sys
import os

pygame.init()

# ================== หน้าจอ ==================
WIDTH, HEIGHT = 600, 400
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("เกมคณิตคิดเร็ว")

# ================== ฟอนต์ ==================
font = pygame.font.SysFont("tahoma", 30)
big_font = pygame.font.SysFont("tahoma", 46)
small_font = pygame.font.SysFont("tahoma", 22)

# ================== สี ==================
BG = (245, 247, 250)
BLACK = (40, 40, 40)
WHITE = (255, 255, 255)

BLUE = (70, 130, 180)
BLUE_HOVER = (60, 115, 160)

GREEN = (60, 170, 120)
GREEN_HOVER = (50, 150, 105)

RED = (200, 80, 80)
GRAY = (230, 230, 230)

CARD = (255, 255, 255)
SHADOW = (210, 210, 210)

# ================== ตัวแปรเกม ==================
score = 0
answer = ""
time_limit = 10
start_time = 0

game_state = "MENU"  # MENU / GAME / GAMEOVER

# ================== High Score ==================
HIGHSCORE_FILE = "highscore.txt"
high_score = int(open(HIGHSCORE_FILE).read()) if os.path.exists(HIGHSCORE_FILE) else 0

def save_high_score(new):
    global high_score
    if new > high_score:
        high_score = new
        with open(HIGHSCORE_FILE, "w") as f:
            f.write(str(high_score))

# ================== ฟังก์ชัน ==================
def new_question():
    a, b = random.randint(1, 20), random.randint(1, 20)
    op = random.choice(["+", "-", "*"])
    return f"{a} {op} {b}", eval(f"{a}{op}{b}")

def draw_button(x, y, w, h, text, color, hover):
    mx, my = pygame.mouse.get_pos()
    is_hover = x < mx < x+w and y < my < y+h
    pygame.draw.rect(screen, hover if is_hover else color, (x, y, w, h), border_radius=12)
    txt = font.render(text, True, WHITE)
    screen.blit(txt, (x + w//2 - txt.get_width()//2, y + h//2 - txt.get_height()//2))
    return is_hover

def draw_card(x, y, w, h):
    pygame.draw.rect(screen, SHADOW, (x+3, y+3, w, h), border_radius=12)
    pygame.draw.rect(screen, CARD, (x, y, w, h), border_radius=12)

question, correct_answer = new_question()
clock = pygame.time.Clock()
running = True

# ================== Loop ==================
while running:
    screen.fill(BG)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        # ---------- MENU ----------
        if game_state == "MENU" and event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            if 200 <= mx <= 400 and 200 <= my <= 250:
                game_state = "GAME"
                score = 0
                answer = ""
                start_time = pygame.time.get_ticks()
                question, correct_answer = new_question()

            if 200 <= mx <= 400 and 270 <= my <= 320:
                running = False

        # ---------- GAME ----------
        elif game_state == "GAME":
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    if answer.isdigit() and int(answer) == correct_answer:
                        score += 1
                    answer = ""
                    start_time = pygame.time.get_ticks()
                    question, correct_answer = new_question()

                elif event.key == pygame.K_BACKSPACE:
                    answer = answer[:-1]
                else:
                    answer += event.unicode

            if event.type == pygame.MOUSEBUTTONDOWN:
                mx, my = pygame.mouse.get_pos()
                if 460 <= mx <= 580 and 20 <= my <= 55:
                    game_state = "MENU"

        # ---------- GAME OVER ----------
        elif game_state == "GAMEOVER" and event.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()
            if 200 <= mx <= 400 and 260 <= my <= 310:
                game_state = "MENU"

    # ================== วาด UI ==================
    if game_state == "MENU":
        title = big_font.render("เกมคณิตคิดเร็ว", True, BLACK)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 70))

        hs = small_font.render(f"คะแนนสูงสุด: {high_score}", True, GREEN)
        screen.blit(hs, (WIDTH//2 - hs.get_width()//2, 130))

        draw_button(200, 200, 200, 50, "เริ่มเกม", BLUE, BLUE_HOVER)
        draw_button(200, 270, 200, 50, "ออก", RED, RED)

    elif game_state == "GAME":
        elapsed = (pygame.time.get_ticks() - start_time) // 1000
        remaining = max(0, time_limit - elapsed)

        if remaining == 0:
            save_high_score(score)
            game_state = "GAMEOVER"

        draw_card(40, 60, 520, 220)

        draw_button(460, 20, 120, 35, "กลับเมนู", GRAY, GRAY)

        screen.blit(font.render(f"โจทย์: {question}", True, BLACK), (80, 90))
        screen.blit(font.render(f"คำตอบ: {answer}", True, BLUE), (80, 140))
        screen.blit(small_font.render(f"เวลา: {remaining}", True, RED), (80, 190))
        screen.blit(small_font.render(f"คะแนน: {score}", True, GREEN), (200, 190))

    elif game_state == "GAMEOVER":
        title = big_font.render("GAME OVER", True, RED)
        screen.blit(title, (WIDTH//2 - title.get_width()//2, 80))

        screen.blit(font.render(f"คะแนนที่ได้: {score}", True, BLACK), (210, 150))
        screen.blit(small_font.render(f"คะแนนสูงสุด: {high_score}", True, GREEN), (230, 190))

        draw_button(200, 260, 200, 50, "กลับเมนู", BLUE, BLUE_HOVER)

    pygame.display.flip()
    clock.tick(30)

pygame.quit()
sys.exit()