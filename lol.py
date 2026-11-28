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


if __name__ == '__main__':
    root = Tk()
    game = Race(root)
    root.mainloop()

