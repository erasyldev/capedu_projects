import pygame
pygame.init()

WIDTH, HEIGHT = 900, 450
win = pygame.display.set_mode((WIDTH, HEIGHT))

dino_img = pygame.image.load('dino.png')
cactus_img = pygame.image.load('cactus.png')
dino_img = pygame.transform.scale(dino_img, (120, 120))
cactus_img = pygame.transform.scale(cactus_img, (40, 60))

GROUND_Y = HEIGHT - 50

class Dino:
    def __init__(self):
        self.image = dino_img
        self.x = 50
        self.y = GROUND_Y - self.image.get_height()
        self.vel_y = 0
        self.gravity = 1
        self.jump_height = -20
        self.is_jumping = False
        self.rect = pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())
    def update(self):
        if self.is_jumping:
            self.vel_y += self.gravity
            self.y += self.vel_y
            if self.y >= GROUND_Y - self.image.get_height():
                self.y = GROUND_Y - self.image.get_height()
                self.is_jumping = False
        self.rect.topleft = (self.x, self.y)
    def jump(self):
        if not self.is_jumping:
            self.is_jumping = True
            self.vel_y = self.jump_height
    def draw(self, win):
        win.blit(self.image, (self.x, self.y))

class Cactus:
    def __init__(self):
        self.image = cactus_img
        self.x = WIDTH
        self.y = GROUND_Y - self.image.get_height()
        self.vel = 12
        self.rect = pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())
    def update(self):
        self.x -= self.vel
        self.rect.topleft = (self.x, self.y)
        if self.x <= -self.image.get_width():
            return True
        return False
    def draw(self, win):
        win.blit(self.image, (self.x, self.y))

def main():
    clock = pygame.time.Clock()
    font = pygame.font.Font(None, 30)

    run = True
    game_active = False
    initial_start = True

    score = 0
    high_score = 0

    dino = None
    cactus = None

    while run:
        clock.tick(60)
        win.fill((255, 255, 255))

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                run = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_SPACE:
                    if not game_active:
                        dino = Dino()
                        cactus = Cactus()
                        score = 0
                        game_active = True
                        initial_start = False
                    else:
                        dino.jump()

        if game_active:
            dino.update()
            reset_cactus = cactus.update()

            if reset_cactus:
                score += 1
                print(f"Score: {score}")
                if score > high_score:
                    high_score = score
                cactus.x = WIDTH

            if dino.rect.colliderect(cactus.rect):
                game_active = False

            pygame.draw.line(win, (0, 0, 0), (0, GROUND_Y), (WIDTH, GROUND_Y), 3)

            dino.draw(win)
            cactus.draw(win)

            score_text = font.render(f'Score: {score}', True, (0, 0, 0))
            high_score_text = font.render(f'High score: {high_score}', True, (0, 0, 0))
            win.blit(score_text, (10, 10))
            win.blit(high_score_text, (WIDTH - 180, 10))
        else:
            if initial_start:
                start_text = font.render('Press SPACE to Start.', True, (0, 0, 0))
                win.blit(start_text, (WIDTH // 2 - start_text.get_width() // 2, HEIGHT // 2 - start_text.get_height() // 2))
            else:
                game_over_text = font.render('Wanna try again?', True, (0, 0, 0))
                game_over_text2 = font.render('Press SPACE to Start', True, (0, 0, 0))
                win.blit(game_over_text, (WIDTH // 2 - game_over_text.get_width() // 2, HEIGHT // 2 - game_over_text.get_height() // 2))
                win.blit(game_over_text2, (WIDTH // 2 - game_over_text2.get_width() // 2, HEIGHT // 2 - game_over_text2.get_height() // 2 + 30))

        pygame.display.update()

    pygame.quit()

if __name__ == '__main__':
    main()