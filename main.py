import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
class WaterMarkerApp:
    def __init__(self, root, width, height):
        self.WIDTH = width
        self.HEIGHT = height
        self.COLOR = '#b3cbe0'
        self.image_path = None
        self.root = root
        self.OPTIONS = ["Top", "Bottom", "Center"]

        self.root.bind("<Button-1>", self.print_coord)
        self.root.title('WaterMark-er')
        self.root.geometry(f'{width}x{height}')
        self.root.resizable(False, False)


        self.canvas = tk.Canvas(
            self.root,
            width=self.WIDTH, height=self.HEIGHT, highlightthickness=0
        )
        self.canvas.pack()
        self.load_background_image('images/bg2.jpg')

        self.container_frame = tk.Frame(self.root, bg="#d3e1ed", width=self.WIDTH, height=200)
        self.container_frame.place(x=0, y=600)

        self.upload_button = tk.Button(
            self.container_frame,
            text='Upload',
            command=self.upload_image
        )

        self.upload_button.config(bg=self.COLOR)
        self.upload_button.place(x=1, y=20)

        self.text_label = tk.Label(self.container_frame, text='WaterMark text: ', bg=self.COLOR)
        self.text_label.place(x=1, y=60)

        self.entry = tk.Entry(self.container_frame)
        self.entry.focus_set()
        self.entry.place(x=100, y=60)

        self.position_label = tk.Label(self.container_frame, text='Position: ', bg=self.COLOR)
        self.position_label.place(x=1, y=100)

        self.selected_option = tk.StringVar(self.container_frame)
        self.selected_option.set(self.OPTIONS[0])
        self.option_menu = tk.OptionMenu(self.container_frame, self.selected_option, *self.OPTIONS)
        self.option_menu.place(x=70, y=100)
        self.option_menu.config(width=6, bg=self.COLOR)

        self.save_button = tk.Button(
            self.container_frame,
            text='Save',
            command=self.save_image
        )

        self.save_button.config(bg=self.COLOR)
        self.save_button.place(x=1, y=140)

    def print_coord(self, event):
        print(f'pos x={event.x}, y={event.y}')

    def load_background_image(self, image_path):
            pil_img = Image.open(image_path).convert('RGBA')
            pil_img = pil_img.resize((self.HEIGHT, self.WIDTH), Image.Resampling.LANCZOS)
            self.bg_img = ImageTk.PhotoImage(pil_img)
            self.canvas_bg = self.canvas.create_image(self.HEIGHT/2, self.WIDTH/2, image=self.bg_img,)
            self.canvas.create_text(
                45, 250, text='WaterMark💦\nYour\nPictures\nAnd\nSave\nThem',
                fill='#3a4854', font=("Helvetica", 30, "italic"),
                anchor="w"
            )


    def upload_image(self):
        try:
            file_types = [
                    ("Image Files", "*.png;*.jpg;*.jpeg;*.gif"),
                    ("PNG Files", "*.png"),
                    ("JPEG Files", "*.jpg;*.jpeg"),
                    ("GIF Files", "*.gif"),
                    ("All Files", "*.*")
                ]
            image_path = filedialog.askopenfilename(
                title='Select an Image',
                filetypes=file_types
            )
            if image_path:
                self.image_path = image_path
                messagebox.showinfo('File selected', f'Image path: {image_path}')
                print('Selected image: ', image_path)
                # self.root.after(1000, lambda: self.display_image(self.image_path))
                # self.display_image(self.image_path)
            else:
                messagebox.showerror('Error', f'Upload an Image.')
        except Exception as e:
            messagebox.showerror('Error', f'An error occurred {e}')

    def display_image(self, image_path):
        pil_img = Image.open(image_path).convert('RGBA')
        self.tk_img = ImageTk.PhotoImage(pil_img)
        # self.canvas.itemconfig()

        # self.canvas.place(x=0, y=0, relwidth=1, relheight=1)
    def save_image(self):
        ...

if __name__ == '__main__':
    root = tk.Tk()
    water_marker = WaterMarkerApp(root, 600, 800)
    root.mainloop()