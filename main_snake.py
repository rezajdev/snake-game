
import tkinter as tk
import random

# محیط و صفحه بازی
# حرکت بدن
# رشد بدن
# واکنش به خارج از محدوده رفتن
# مردن
# میوه


class Game:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Snake")

        self.width = 800
        self.height = 600
        self.game_over = False

        self.root.resizable(False, False)

        self.background = tk.Canvas(
            self.root,
            width=self.width,
            height=self.height,
            bg="black"
        )
        self.background.pack()

        self.snake = Snake()
        self.apple()



        self.root.bind("<Up>", self.go_up)
        self.root.bind("<Down>", self.go_down)
        self.root.bind("<Left>", self.go_left)
        self.root.bind("<Right>", self.go_right)

        self.root.after(100, self.run)
        self.root.mainloop()

    def run(self):
        if self.game_over:
            return


        self.snake.move()

        head = self.snake.snake_head()

        # بررسی خوردن سیب
        if head == self.apple_position:
            self.snake.grow()
            self.apple()

        # بررسی برخورد با بدن
        if head in self.snake.snake_body[1:]:
            self.end_game()
            return

        self.draw()

        self.root.after(100, self.run)

    def draw(self):
        self.background.delete("all")
        self.background.create_text(
            20,
            20,
            text=self.snake.score,
            fill="white",
            font=("Arial", 20, "bold"))

        # رسم سیب
        x, y = self.apple_position
        self.background.create_oval(
            x - 10, y - 10,
            x + 10, y + 10,
            fill="white"
        )

        # رسم مار
        for i, (x, y) in enumerate(self.snake.snake_body):
            color = "red" if i == 0 else "green"

            self.background.create_oval(
                x - 10, y - 10,
                x + 10, y + 10,
                fill=color
            )

    def end_game(self):
        self.game_over = True

        self.background.create_text(
            self.width // 2,
            self.height // 2,
            text="GAME OVER",
            fill="white",
            font=("Arial", 40, "bold")
        )

    def apple(self):
        # تمام خانه‌های ممکن
        positions = [
            [x, y]
            for x in range(20, self.width, 20)
            for y in range(20, self.height, 20)
        ]

        # حذف خانه‌هایی که بدن مار اشغال کرده
        available = [
            pos for pos in positions
            if pos not in self.snake.snake_body
        ]

        if available:
            self.apple_position = random.choice(available)
        else:
            self.game_over = True
            self.apple_position = None

    def go_up(self, event):
        if self.snake.direction != "down":
            self.snake.set_direction("up")

    def go_down(self, event):
        if self.snake.direction != "up":
            self.snake.set_direction("down")

    def go_left(self, event):
        if self.snake.direction != "right":
            self.snake.set_direction("left")

    def go_right(self, event):
        if self.snake.direction != "left":
            self.snake.set_direction("right")


class Snake:
    def __init__(self):
        self.__snake = [
            [100, 100],
            [80, 100],
            [60, 100],
            [40, 100]
        ]

        self.__direction = "right"

    @property
    def direction(self):
        return self.__direction

    @property
    def score(self):
        return len(self.__snake)-1

    @property
    def snake_body(self):
        return [segment.copy() for segment in self.__snake]

    def snake_head(self):
        return self.__snake[0].copy()

    def set_direction(self, direction):
        self.__direction = direction

    def move(self):
        x, y = self.__snake[0]

        if self.__direction == "up":
            y -= 20
        elif self.__direction == "down":
            y += 20
        elif self.__direction == "left":
            x -= 20
        elif self.__direction == "right":
            x += 20

        # عبور از دیواره‌ها
        x %= 800
        y %= 600

        self.__snake.insert(0, [x, y])
        self.__snake.pop()

    def grow(self):
        self.__snake.append(self.__snake[-1].copy())


Game()
