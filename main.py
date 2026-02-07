import pygame
import sys

# 1. 초기화 및 창 설정
pygame.init()
screen_width = 600
screen_height = 800
screen = pygame.display.set_mode((screen_width, screen_height))
pygame.display.set_caption("벽돌 깨기 게임 - 정식 버전")

# 색상 및 폰트 설정
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
BLUE = (0, 100, 255)
GREEN = (0, 255, 0)
RED = (255, 50, 50)
YELLOW = (255, 255, 0) # 벽돌 색상 추가
font = pygame.font.SysFont("malgungothic", 40)

clock = pygame.time.Clock()

# 2. 게임 변수 설정
paddle_width = 120
paddle_height = 25
paddle_x = (screen_width // 2) - (paddle_width // 2)
paddle_y = screen_height - 60
paddle_speed = 10

ball_radius = 12
ball_x = screen_width // 2
ball_y = screen_height // 2
ball_dx = 5
ball_dy = -5

score = 0
game_over = False

# --- [추가] 벽돌 생성 함수 ---
def create_bricks():
    bricks = []
    for i in range(5):        # 5줄
        for j in range(7):    # 7열
            # Rect(x, y, 가로, 세로) - 간격을 조절하여 배치
            brick = pygame.Rect(j * 82 + 15, i * 35 + 70, 75, 25)
            bricks.append(brick)
    return bricks

brick_list = create_bricks()

# 3. 게임 메인 루프
while True:
    screen.fill(WHITE)

    # 이벤트 처리
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()
        
        # 재시작 로직 (R키)
        if game_over and event.type == pygame.KEYDOWN:
            if event.key == pygame.K_r:
                ball_x, ball_y = screen_width // 2, screen_height // 2
                ball_dx, ball_dy = 5, -5
                score = 0
                brick_list = create_bricks() # 벽돌 다시 생성
                game_over = False

    if not game_over:
        # 패들 이동
        keys = pygame.key.get_pressed()
        if keys[pygame.K_LEFT] and paddle_x > 0:
            paddle_x -= paddle_speed
        if keys[pygame.K_RIGHT] and paddle_x < screen_width - paddle_width:
            paddle_x += paddle_speed

        # 공 이동
        ball_x += ball_dx
        ball_y += ball_dy

        # 벽 충돌 반사 (좌, 우, 천장)
        if ball_x - ball_radius <= 0 or ball_x + ball_radius >= screen_width:
            ball_dx *= -1
        if ball_y - ball_radius <= 0:
            ball_dy *= -1

        # 충돌 판정을 위한 Rect 생성
        paddle_rect = pygame.Rect(paddle_x, paddle_y, paddle_width, paddle_height)
        ball_rect = pygame.Rect(ball_x - ball_radius, ball_y - ball_radius, ball_radius * 2, ball_radius * 2)

        # 패들 충돌
        if ball_rect.colliderect(paddle_rect):
            ball_dy *= -1
            ball_y = paddle_y - ball_radius

        # --- [추가] 벽돌 충돌 처리 ---
        for b in brick_list[:]:
            if ball_rect.colliderect(b):
                ball_dy *= -1
                brick_list.remove(b)
                score += 1
                # 난이도 조절: 벽돌 5개 깰 때마다 속도 증가
                if score % 5 == 0:
                    ball_dx *= 1.1
                    ball_dy *= 1.1
                break # 한 프레임에 벽돌 하나만 처리

        # 모든 벽돌을 다 깼을 때 (승리)
        if not brick_list:
            game_over = True

        # 바닥 추락 시 게임 오버
        if ball_y > screen_height:
            game_over = True

    # 4. 그리기 영역
    # 패들과 공 그리기
    pygame.draw.rect(screen, GREEN, (paddle_x, paddle_y, paddle_width, paddle_height))
    pygame.draw.circle(screen, RED, (int(ball_x), int(ball_y)), ball_radius)

    # --- [추가] 벽돌 그리기 ---
    for b in brick_list:
        pygame.draw.rect(screen, YELLOW, b)
        pygame.draw.rect(screen, BLACK, b, 1) # 벽돌 테두리

    # 점수 표시
    score_text = font.render(f"Score: {score}", True, BLACK)
    screen.blit(score_text, (20, 10))

    # 게임 종료/승리 메시지
    if game_over:
        msg = "SUCCESS!" if not brick_list else "GAME OVER!"
        over_text = font.render(f"{msg} (Press R to Restart)", True, RED)
        text_rect = over_text.get_rect(center=(screen_width//2, screen_height//2))
        screen.blit(over_text, text_rect)

    pygame.display.flip()
    clock.tick(60)