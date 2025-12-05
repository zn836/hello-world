#!/usr/bin/env python3
"""
贪吃蛇游戏 (Snake Game)
使用方向键控制蛇的移动，吃到食物后蛇会变长，碰到墙壁或自己就会游戏结束
"""

import pygame
import random
import sys

# 初始化pygame
pygame.init()

# 颜色定义
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
DARK_GREEN = (0, 155, 0)

# 游戏窗口设置
WINDOW_WIDTH = 800
WINDOW_HEIGHT = 600
CELL_SIZE = 20

# 游戏速度（FPS）
GAME_SPEED = 10

class Snake:
    def __init__(self):
        """初始化蛇"""
        self.length = 1
        self.positions = [((WINDOW_WIDTH // 2), (WINDOW_HEIGHT // 2))]
        self.direction = random.choice([pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT])
        self.color = GREEN
        self.score = 0

    def get_head_position(self):
        """获取蛇头位置"""
        return self.positions[0]

    def update(self):
        """更新蛇的位置"""
        cur = self.get_head_position()
        x, y = cur

        if self.direction == pygame.K_UP:
            y -= CELL_SIZE
        elif self.direction == pygame.K_DOWN:
            y += CELL_SIZE
        elif self.direction == pygame.K_LEFT:
            x -= CELL_SIZE
        elif self.direction == pygame.K_RIGHT:
            x += CELL_SIZE

        self.positions.insert(0, (x, y))

        if len(self.positions) > self.length:
            self.positions.pop()

    def reset(self):
        """重置蛇的状态"""
        self.length = 1
        self.positions = [((WINDOW_WIDTH // 2), (WINDOW_HEIGHT // 2))]
        self.direction = random.choice([pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT])
        self.score = 0

    def render(self, surface):
        """绘制蛇"""
        for i, pos in enumerate(self.positions):
            rect = pygame.Rect(pos[0], pos[1], CELL_SIZE, CELL_SIZE)
            if i == 0:  # 蛇头
                pygame.draw.rect(surface, DARK_GREEN, rect)
                pygame.draw.rect(surface, GREEN, rect, 1)
            else:  # 蛇身
                pygame.draw.rect(surface, GREEN, rect)
                pygame.draw.rect(surface, DARK_GREEN, rect, 1)

    def handle_keys(self, key):
        """处理键盘输入"""
        if key == pygame.K_UP and self.direction != pygame.K_DOWN:
            self.direction = pygame.K_UP
        elif key == pygame.K_DOWN and self.direction != pygame.K_UP:
            self.direction = pygame.K_DOWN
        elif key == pygame.K_LEFT and self.direction != pygame.K_RIGHT:
            self.direction = pygame.K_LEFT
        elif key == pygame.K_RIGHT and self.direction != pygame.K_LEFT:
            self.direction = pygame.K_RIGHT


class Food:
    def __init__(self):
        """初始化食物"""
        self.position = (0, 0)
        self.color = RED
        self.randomize_position()

    def randomize_position(self):
        """随机生成食物位置"""
        x = random.randint(0, (WINDOW_WIDTH // CELL_SIZE) - 1) * CELL_SIZE
        y = random.randint(0, (WINDOW_HEIGHT // CELL_SIZE) - 1) * CELL_SIZE
        self.position = (x, y)

    def render(self, surface):
        """绘制食物"""
        rect = pygame.Rect(self.position[0], self.position[1], CELL_SIZE, CELL_SIZE)
        pygame.draw.rect(surface, self.color, rect)
        pygame.draw.rect(surface, WHITE, rect, 1)


class Game:
    def __init__(self):
        """初始化游戏"""
        self.screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
        pygame.display.set_caption('贪吃蛇游戏 - Snake Game')
        self.clock = pygame.time.Clock()
        self.snake = Snake()
        self.food = Food()
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)

    def check_collision(self):
        """检查碰撞"""
        head_x, head_y = self.snake.get_head_position()

        # 检查是否撞墙
        if (head_x < 0 or head_x >= WINDOW_WIDTH or
            head_y < 0 or head_y >= WINDOW_HEIGHT):
            return True

        # 检查是否撞到自己
        if len(self.snake.positions) > 1:
            for segment in self.snake.positions[1:]:
                if self.snake.get_head_position() == segment:
                    return True

        return False

    def check_food_collision(self):
        """检查是否吃到食物"""
        if self.snake.get_head_position() == self.food.position:
            self.snake.length += 1
            self.snake.score += 10
            self.food.randomize_position()

            # 确保食物不会出现在蛇身上
            while self.food.position in self.snake.positions:
                self.food.randomize_position()

    def draw_text(self, text, position, font=None, color=WHITE):
        """绘制文本"""
        if font is None:
            font = self.font
        text_surface = font.render(text, True, color)
        self.screen.blit(text_surface, position)

    def game_over_screen(self):
        """游戏结束画面"""
        self.screen.fill(BLACK)
        self.draw_text('游戏结束!', (WINDOW_WIDTH // 2 - 80, WINDOW_HEIGHT // 2 - 60))
        self.draw_text(f'最终得分: {self.snake.score}', (WINDOW_WIDTH // 2 - 100, WINDOW_HEIGHT // 2 - 10))
        self.draw_text('按空格键重新开始', (WINDOW_WIDTH // 2 - 120, WINDOW_HEIGHT // 2 + 40),
                      self.small_font)
        self.draw_text('按ESC键退出', (WINDOW_WIDTH // 2 - 90, WINDOW_HEIGHT // 2 + 70),
                      self.small_font)
        pygame.display.flip()

        waiting = True
        while waiting:
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_SPACE:
                        self.snake.reset()
                        self.food.randomize_position()
                        waiting = False
                    elif event.key == pygame.K_ESCAPE:
                        pygame.quit()
                        sys.exit()

    def run(self):
        """运行游戏主循环"""
        running = True

        while running:
            # 处理事件
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
                elif event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE:
                        running = False
                    else:
                        self.snake.handle_keys(event.key)

            # 更新游戏状态
            self.snake.update()

            # 检查碰撞
            if self.check_collision():
                self.game_over_screen()

            # 检查是否吃到食物
            self.check_food_collision()

            # 绘制游戏画面
            self.screen.fill(BLACK)
            self.snake.render(self.screen)
            self.food.render(self.screen)

            # 显示得分
            self.draw_text(f'得分: {self.snake.score}', (10, 10), self.small_font)

            # 显示操作提示
            self.draw_text('方向键控制 | ESC退出', (WINDOW_WIDTH - 230, 10),
                          self.small_font, (150, 150, 150))

            pygame.display.flip()
            self.clock.tick(GAME_SPEED)

        pygame.quit()


def main():
    """主函数"""
    game = Game()
    game.run()


if __name__ == '__main__':
    main()
