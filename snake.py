import pygame

class Snake:
    def __init__(self, start_pos):
        self.body = [start_pos]
        self.direction = (1, 0)
        self.grow_pending = False

    def set_direction(self, new_dir):
        # Prevent reversing into itself
        if (new_dir[0] == -self.direction[0] and new_dir[1] == -self.direction[1]):
            return
        self.direction = new_dir

    def move(self):
        head = self.body[0]
        new_head = (head[0] + self.direction[0], head[1] + self.direction[1])
        self.body.insert(0, new_head)
        if self.grow_pending:
            self.grow_pending = False
        else:
            self.body.pop()

    def grow(self):
        self.grow_pending = True

    def collides_self(self):
        return self.body[0] in self.body[1:]

    def collides_point(self, point):
        return self.body[0] == point

    def get_head(self):
        return self.body[0]

    def get_body(self):
        return list(self.body)

    def draw(self, surface, cell_size, color=(220, 30, 30)):
        base_color = color
        # draw body with subtle shading per segment
        for idx, p in enumerate(self.body):
            x = p[0] * cell_size
            y = p[1] * cell_size
            rect = pygame.Rect(x, y, cell_size, cell_size)
            # darker as we go towards the tail
            shade_factor = max(0.45, 1 - (idx * 0.05))
            seg_color = (
                int(base_color[0] * shade_factor),
                int(base_color[1] * shade_factor),
                int(base_color[2] * shade_factor),
            )
            # rounded segments
            rr = max(1, cell_size // 4)
            pygame.draw.rect(surface, seg_color, rect, border_radius=rr)
            # subtle border for depth
            border = (
                max(0, seg_color[0] - 30),
                max(0, seg_color[1] - 30),
                max(0, seg_color[2] - 30),
            )
            pygame.draw.rect(surface, border, rect, width=max(1, cell_size // 12), border_radius=rr)

        # draw head with eyes to show direction
        if len(self.body) > 0:
            head = self.body[0]
            hx = head[0] * cell_size
            hy = head[1] * cell_size
            head_rect = pygame.Rect(hx, hy, cell_size, cell_size)
            head_color = base_color
            pygame.draw.rect(surface, head_color, head_rect, border_radius=max(1, cell_size // 3))
            # small highlight on head
            hl_color = (min(255, head_color[0] + 40), min(255, head_color[1] + 40), min(255, head_color[2] + 40))
            pygame.draw.rect(
                surface,
                hl_color,
                pygame.Rect(hx + cell_size // 6, hy + cell_size // 6, cell_size // 2, cell_size // 3),
                border_radius=max(1, cell_size // 6),
            )
            # eyes based on direction
            dx, dy = self.direction
            eye_r = max(1, cell_size // 8)
            if dx > 0:  # right
                eyes = [(hx + cell_size * 0.7, hy + cell_size * 0.3), (hx + cell_size * 0.7, hy + cell_size * 0.7)]
            elif dx < 0:  # left
                eyes = [(hx + cell_size * 0.3, hy + cell_size * 0.3), (hx + cell_size * 0.3, hy + cell_size * 0.7)]
            elif dy > 0:  # down
                eyes = [(hx + cell_size * 0.3, hy + cell_size * 0.7), (hx + cell_size * 0.7, hy + cell_size * 0.7)]
            else:  # up (including default)
                eyes = [(hx + cell_size * 0.3, hy + cell_size * 0.3), (hx + cell_size * 0.7, hy + cell_size * 0.3)]

            for ex, ey in eyes:
                pygame.draw.circle(surface, (255, 255, 255), (int(ex), int(ey)), eye_r)
                pygame.draw.circle(surface, (0, 0, 0), (int(ex), int(ey)), max(1, eye_r - 1))
