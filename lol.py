from tkinter import *
from PIL import Image, ImageTk
from random import *

class Race:
    def __init__(self, root):
        self.root =root
        self.root.title('Гонки')
        self.root.geometry('800x650')
        self.root.resizable(False, False)


        self.button = []

        self.total_laps = 3
        self.player_progress = 0
        self.bot_progress = 0

        self.running = False
        self.finished = False

        self.boost_ticks = 0
        self.bot_boost_ticks = 0
        self.boost_cooldown = 0

        self.target_key = None
        self.root.bind('<Key>', self.check_key)

        self.player_speed = 0.0022
        self.bot_speed = 0.0024
        self.boost_speed = 0.0015


#----------- фон ---------------
        self.canvas = Canvas(self.root,
                            width=800, height=600,
                            highlightthickness=0)
        self.canvas.pack(fill="both", expand=True)

        try:
            img = Image.open('трасса.jpg')
            img = img.resize((800, 630))
            self.tk_img = ImageTk.PhotoImage(img)
        
            self.canvas.create_image(0, 0,
                                    image=self.tk_img,
                                    anchor='nw')
        
        except FileNotFoundError:
            self.canvas.configure(bg='grey')
            print('Фоновое изображение не найдено!')

# ----------- cars -------------        
        try:
            self.car_blue = PhotoImage(file="синяя.png").subsample(10,10)
            self.car_red = PhotoImage(file="красная.png").subsample(10,10)


            self.car_blue_id = self.canvas.create_image(450, 600,
                                                        image=self.car_blue)

            self.car_red_id = self.canvas.create_image(350, 600,
                                                       image=self.car_red)

        except TclError:
            print('Изображение машинок не найдено!')

        self.show_menu()

#----------- чистка экрана ----------
    def clear_ui(self):
        self.canvas.delete('ui')

        for button in self.button:
            button.destroy()

        self.button.clear()


#-------------- menu ----------
    def show_menu(self):
        self.clear_ui()

        text =self.canvas.create_text(
            400, 150,
            text="Гонки по трассе!",
            font=("Arial", 30, "bold"),
            fill="black",
            tags='ui')

        x1, y1, x2, y2 = self.canvas.bbox(text)
        bg_id = self.canvas.create_rectangle(
            x1 - 15, y1 - 8,
            x2 + 15, y2 + 8,
            fill="white",
            outline="",
            width=2,
            tags='ui')

        self.canvas.tag_lower(bg_id,text)


        button = Button(
            self.root,
            text="Начать",
            font=('Arial', 16, 'bold'),
            width=12, height=2,
            bg='white',
            command=self.show_game)


        self.button.append(button)

        self.canvas.create_window(
            400, 290,
            window=button,
            tags='ui')

#------------ game ---------
    def spaw_key(self):
        if not self.running:
            return

        self.canvas.delete('qte')

        self.target_key = choice(['w', 'a', 's', 'd'])

        x = 400
        y = 300
        r = 25

        self.canvas.create_oval(
            x - r, y - r, x + r, y + r,
            fill='yellow',
            outline='black',
            width=3,
            tags=('ui', 'qte'))

        self.canvas.create_text(
            x, y,
            text=self.target_key.upper(),
            font=('Arial', 20, 'bold'),
            fill='black',
            tags=('ui', 'qte'))

        self.root.after(2000, self.spaw_key)

    def check_key(self, event):
        if not self.running or self.target_key is None:
            return

        ru_en = {'ц': 'w', 'ф': 'a', 'ы': 's', 'в': 'd'}
        pressed = event.char.lower()
        pressed = ru_en.get(pressed, pressed)

        if pressed == self.target_key:
            self.boost_ticks = 40
            self.target_key = None
            self.canvas.delete('qte')

    def update_speed(self):
        if not self.running:
            return

        current_speed = self.player_speed
        if self.boost_ticks > 0:
            current_speed += self.boost_speed
            self.boost_ticks -= 1

        bot_current_speed = self.bot_speed
        if self.bot_boost_ticks > 0:
            bot_current_speed += self.boost_speed
            self.bot_boost_ticks -= 1
        elif random() < 0.015:
            self.bot_boost_ticks = randint(20, 45)

        self.player_progress += current_speed
        self.bot_progress += bot_current_speed

        stat_y = 600
        finish_y = 50

        blue_y = stat_y + (finish_y - stat_y) * self.player_progress
        red_y = stat_y + (finish_y - stat_y) * self.bot_progress

        self.canvas.coords(self.car_blue_id, 450 , blue_y)
        self.canvas.coords(self.car_red_id, 350 , red_y)

        if self.player_progress >= 1.0 or self.bot_progress >= 1.0:
            self.running = False
            self.finished = True
            self.canvas.delete('qte')

            if self.player_progress >= self.bot_progress:
                winner = 'Вы победили!'
            else:
                winner = 'Победил бот!'

            text_fin = self.canvas.create_text(
                400,300,
                text=winner,
                font=('Arial', 30 , 'bold'),
                fill='black',
                tags='ui')

            x1, y1, x2, y2 = self.canvas.bbox(text_fin)

            bg_fn = self.canvas.create_rectangle(
                x1 - 20, y1 - 10, x2 + 20, y2 + 10,
                fill="white",
                outline="black",
                width=2,
                tags="ui")
            self.canvas.tag_lower(bg_fn,text_fin)

            btn_restart = Button(
                self.root,
                text="Заново",
                font=("Arial", 14, "bold"),
                width=16, height=2,
                bg="white",
                command=self.show_game)

            btn_menu = Button(
                self.root,
                text="Вернуться в меню",
                font=("Arial", 14, "bold"),
                width=16, height=2,
                bg="white",
                command=self.show_menu)

            self.button.append(btn_restart)
            self.button.append(btn_menu)

            self.canvas.create_window(400, 400, window=btn_restart, tags='ui')
            self.canvas.create_window(400, 470, window=btn_menu, tags='ui')
            return

        self.root.after(20,self.update_speed)


    def show_game(self):
        self.clear_ui()
        self.player_progress = 0
        self.bot_progress = 0
        self.running = True
        self.finished = False

        self.update_speed()
        self.spaw_key()

if __name__ == '__main__':
    root = Tk()
    game = Race(root)
    root.mainloop()

