import pygame
import random
import sys

pygame.init()

WIDTH, HEIGHT = 900, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("BATTLE OF BRAINS")
clock = pygame.time.Clock()


WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (50, 100, 255)
RED = (255, 70, 70)
GREEN = (0, 200, 100)
PURPLE = (150, 0, 200)
SKY = (135, 206, 235)
YELLOW = (255, 255, 0)


font = pygame.font.SysFont("Arial", 30)
small_font = pygame.font.SysFont("Arial", 24)
large_font = pygame.font.SysFont("Arial", 45)

player_width = 100
player_height = 20
player_x = WIDTH // 2
player_y = HEIGHT - 50
player_speed = 6


score = 0
fall_speed = 2.5


questions = [
    {"question": "what is your name(mam/sir)?", "correct": "janani", "wrong": ["prathika", "ithaya", "kavidharashini"]},
    {"question": "Which keyword is used to define a function in Python?", "correct": "def", "wrong": ["func", "function", "define"]},
    {"question": "What is the output of: print(2 ** 3)?", "correct": "8", "wrong": ["6", "9", "5"]},
    {"question": "Which data type is immutable in Python?", "correct": "Tuple", "wrong": ["List", "Dictionary", "Set"]},
    {"question": "What symbol is used for comments in Python?", "correct": "#", "wrong": ["//", "<!-- -->", "/* */"]},
    {"question": "Which keyword is used to create a class in Python?", "correct": "class", "wrong": ["def", "object", "struct"]},
    {"question": "Which function converts a string '123' to an integer?", "correct": "int()", "wrong": ["str()", "float()", "parseInt()"]},
    {"question": "Which operator is used for floor division in Python?", "correct": "//", "wrong": ["/", "%", "**"]},
    {"question": "which data types store true or false values","correct":"booleon","wrong":["integer","string","float"]},
    {"question":"how many types are in the loops","correct":"two","wrong":["one","three","four"]},
]

class FallingAnswer:
    def __init__(self, text, x, correct):
        self.text = text
        self.x = x
        self.y = -50
        self.correct = correct
        self.speed = fall_speed
        self.width = 150
        self.height = 50

    def draw(self):
        color = RED if self.correct else RED
        pygame.draw.rect(screen, color, (self.x, self.y, self.width, self.height), border_radius=10)
        txt = small_font.render(self.text, True, WHITE)
        screen.blit(txt, (self.x + 10, self.y + 10))

    def move(self):
        self.y += self.speed

def create_answers(question_data):
    options = [question_data["correct"]] + question_data["wrong"]
    random.shuffle(options)
    positions = [80, 280, 480, 680]
    return [FallingAnswer(options[i], positions[i], options[i] == question_data["correct"]) for i in range(4)]

def draw_player():
    pygame.draw.rect(screen, BLUE, (player_x, player_y, player_width, player_height), border_radius=10)

def draw_text(text, font_obj, color, x, y):
    screen.blit(font_obj.render(text, True, color), (x, y))

def start_screen():
    while True:
        screen.fill(SKY)
        draw_text("🎮 CATCH THE CORRECT ANSWER", large_font, PURPLE, 120, 150)
        draw_text("Move using LEFT and RIGHT arrows", font, BLACK, 220, 260)
        draw_text("Catch the correct answer to score points!", font, BLACK, 160, 320)
        draw_text("Press SPACE to Start", large_font, RED, 230, 430)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                return

def game_over_screen():
    while True:
        screen.fill(BLACK)
        draw_text("🎉 GAME OVER", large_font, RED, 300, 180)
        draw_text(f"Final Score: {score}", font, WHITE, 350, 280)
        draw_text("Press Q to Quit", font, YELLOW, 340, 350)
        pygame.display.update()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN and event.key == pygame.K_q:
                pygame.quit()
                sys.exit()

def main_game():
    global player_x, score
    score = 0
    question_index = 0
    current_question = questions[question_index]
    answers = create_answers(current_question)

    while True:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()

        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT]:
            player_x -= player_speed
        if keys[pygame.K_RIGHT]:
            player_x += player_speed
        player_x = max(0, min(player_x, WIDTH - player_width))

        screen.fill(SKY)
        draw_text(f"Question: {current_question['question']}", font, BLACK, 40, 20)
        draw_text(f"Score: {score}", font, BLACK, 40, 70)

        draw_player()


        next_question = False

        for answer in answers:
            answer.move()
            answer.draw()


            if pygame.Rect(player_x, player_y, player_width, player_height).colliderect(
                pygame.Rect(answer.x, answer.y, answer.width, answer.height)
            ):
                if answer.correct:
                    score += 10
                next_question = True
                break


            elif answer.y > HEIGHT:
                next_question = True
                break

        if next_question:
            question_index += 1
            if question_index >= len(questions):
                game_over_screen()
            else:
                current_question = questions[question_index]
                answers = create_answers(current_question)

        pygame.display.update()

if __name__ == "__main__":
    start_screen()
    main_game()
