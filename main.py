import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk, ImageDraw, ImageFont
# background image from Unsplash
class WaterMarkerApp:
    def __init__(self, root, width, height):
        self.WIDTH = width
        self.HEIGHT = height
        self.COLOR = '#b3cbe0'
        self.image_path = None
        self.mark = None
        self.marked_image_path = None
        self.root = root
        self.watermark_color = None
        self.pil_img = None
        self.watermark_img = None
        self.marked_up_img_to_save = None
        self.image_to_display = None


        self.POS_OPTIONS = {
            'Top-Left': [0, 3, 120, 20],
            'Top-Right': [480, 3, 600, 20],
            'Bottom-Left': [0, 583, 120, 600],
            'Bottom-Right': [480, 583, 600, 600],
            'Center': [230, 288, 350, 305]
        }
        self.root.title('WaterMark-er')
        self.root.geometry(f'{width}x{height}')
        self.root.resizable(False, False)


        self.canvas = tk.Canvas(
            self.root,
            width=self.WIDTH, height=self.HEIGHT, highlightthickness=0
        )

        self.canvas_bg = None
        self.canvas_text = None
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

        self.mark_label = tk.Label(self.container_frame, text='WaterMark text: ', bg=self.COLOR)
        self.mark_label.place(x=1, y=60)

        self.mark_entry = tk.Entry(self.container_frame)
        self.mark_entry.focus_set()
        self.mark_entry.place(x=100, y=60)

        self.submit_mark = tk.Button(self.container_frame, text='Submit', bg=self.COLOR, command=self.process_watermark)
        self.submit_mark.place(x=240, y=60)

        self.position_label = tk.Label(self.container_frame, text='Position: ', bg=self.COLOR)
        self.position_label.place(x=1, y=100)

        self.options_list = [k for k in self.POS_OPTIONS]

        self.selected_option = tk.StringVar(self.container_frame)
        self.selected_option.set(self.options_list[0])
        self.mark_pos = self.selected_option
        self.option_menu = tk.OptionMenu(self.container_frame, self.selected_option, *self.options_list, command=self.on_option_change)
        self.option_menu.place(x=70, y=100)
        self.option_menu.config(width=6, bg=self.COLOR)

        self.view_button = tk.Button(
            self.container_frame, text='View', bg=self.COLOR, command=self.display_image
        )

        self.save_button = tk.Button(
            self.container_frame,
            text='Save',
            command=self.save_image
        )

        self.save_button.config(bg=self.COLOR)
        # self.save_button.place(x=560, y=60)

        self.color_label = tk.Label(
            self.container_frame, text='Color: ', bg=self.COLOR,
        )
        self.color_label.place(x=1, y=140)

        self.color_entry = tk.Entry(self.container_frame)
        self.color_entry.place(x=60, y=140)

        self.submit_color = tk.Button(self.container_frame, text='Submit', command=self.get_color, bg=self.COLOR)
        self.submit_color.place(x=200, y=140)
    def show_view_and_save_button(self):
        if self.mark and self.image_path and self.watermark_color:
            self.view_button.place(x=560, y=20)  # show view button
            self.save_button.place(x=560, y=60)  # show save button
            return

    def get_color(self):
        if self.no_img_error(): return
        self.watermark_color = self.color_entry.get()
        self.color_entry.delete(0, tk.END)
        self.mark_entry.focus_set()
        self.show_view_and_save_button()
        if not self.watermark_color:
            messagebox.showerror('Error', 'Input A color.')

    def on_option_change(self, *args):
        self.mark_pos = self.selected_option


    def load_background_image(self, bg_image_path):
            pil_img = Image.open(bg_image_path).convert('RGBA')
            pil_img = pil_img.resize((self.HEIGHT, self.WIDTH), Image.Resampling.LANCZOS)
            self.bg_img = ImageTk.PhotoImage(pil_img)
            self.canvas_bg = self.canvas.create_image(self.HEIGHT/2, self.WIDTH/2, image=self.bg_img,)
            self.canvas_text = self.canvas.create_text(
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
                messagebox.showinfo('File selected', f'Image path:\n{image_path}')
                self.pil_img = Image.open(image_path).convert('RGBA')
            else:
                messagebox.showerror('Error', f'Upload an Image.')
        except Exception as e:
            messagebox.showerror('Error', f'An error occurred\n{e}.')


    def mark_up_image(self):
        if not self.pil_img:
            messagebox.showwarning('Warning', 'Please load an image first.')
            return
        self.image_to_display = self.pil_img.resize((self.HEIGHT, self.WIDTH), Image.Resampling.LANCZOS)
        self.marked_up_img_to_save = self.pil_img.copy().convert("RGBA")
        # coordinates = self.POS_OPTIONS[self.mark_pos.get()]
        original_width, original_height = self.pil_img.size
        canvas_width, canvas_height = 600, 600
        scale_x = original_width / canvas_width
        scale_y = original_height / canvas_height

        # Get canvas coordinates from the user's selection
        coords_canvas = self.POS_OPTIONS[self.mark_pos.get()]
        x1_canvas, y1_canvas, x2_canvas, y2_canvas = coords_canvas

        # Calculate scaled coordinates for the unresized image
        x1_save, y1_save = int(x1_canvas * scale_x), int(y1_canvas * scale_y)
        x2_save, y2_save = int(x2_canvas * scale_x), int(y2_canvas * scale_y)
        if self.watermark_color:
            try:
                watermark_img_show = self.create_watermark_img(
                    x1_canvas, y1_canvas, x2_canvas, y2_canvas,
                    self.watermark_color, 0.5
                )

                # Create watermark image for saving (using the scaled coordinates)
                watermark_img_save = self.create_watermark_img(
                    x1_save, y1_save, x2_save, y2_save,
                    self.watermark_color, 0.5
                )
            except Exception as e:
                messagebox.showerror('Error', f'Error creating watermark image: {e}')
                return
        else:
            messagebox.showerror('Error', 'Input a color.')
            return
        self.image_to_display.paste(watermark_img_show, (x1_canvas, y1_canvas), watermark_img_show)

        self.marked_up_img_to_save = self.pil_img.copy().convert("RGBA")
        self.marked_up_img_to_save.paste(watermark_img_save, (x1_save, y1_save), watermark_img_save)



    def display_image(self):
        self.mark_up_image()
        self.tk_img = ImageTk.PhotoImage(self.image_to_display)
        # update canvas to show image
        self.canvas.itemconfig(self.canvas_bg, image=self.tk_img)
        self.canvas.itemconfig(self.canvas_text, text='')

    def validate_length(self, text, max_chars):
        return len(text.strip()) <= max_chars

    def create_watermark_img(self, x1, y1, x2, y2, fill_color, alpha):
        width = x2 - x1
        height = y2 - y1
        rectangle_image = Image.new('RGBA', (width, height), (0, 0, 0, 0))
        draw = ImageDraw.Draw(rectangle_image)

        r, g, b = root.winfo_rgb(fill_color)
        r, g, b = r // 256, g // 256, b // 256
        fill_rgba = (r, g, b, int(alpha * 255))
        draw.rectangle([0, 0, width, height], fill=fill_rgba)
        if self.mark:
            try:
                font = ImageFont.truetype("Helvetica.ttf", 15)
            except IOError:
                font = ImageFont.load_default()
            text_anchor_pos = (width / 2, height / 2)
            draw.text(text_anchor_pos, self.mark, fill='white', font=font, anchor='mm')
        self.watermark_img = rectangle_image
        return self.watermark_img

    def no_img_error(self):
        if not self.image_path:
            messagebox.showerror('Error', 'Upload an Image first')
            return True
        return False
    def process_watermark(self):
        if self.no_img_error(): return
        mark = self.mark_entry.get().strip()
        max_chars = 15
        if mark == '':
            messagebox.showerror('Error', f'Should contain at least 1 character.')
            return
        if self.validate_length(mark, max_chars):
            self.mark = mark
            self.mark_entry.delete(0, tk.END)
            self.color_entry.focus_set()
            self.show_view_and_save_button()
        else:
            messagebox.showerror('Error', f'Should not be more than {max_chars} characters.')
            return
    def save_image(self):
        if not self.marked_up_img_to_save:
            print('No image to save')
            messagebox.showwarning('Warning', 'No image to save, upload an Image')
            return
        self.marked_image_path = filedialog.asksaveasfilename(
            title='Save Image: ', defaultextension='.png',
            filetypes=[("PNG files", "*.png"), ("JPEG files", "*.jpg")]
        )
        if self.marked_image_path:
            try:
                self.marked_up_img_to_save.save(self.marked_image_path)
                messagebox.showinfo('Image saved', f'Image saved successfully to {self.marked_image_path}')
            except Exception as e:
                messagebox.showerror('Error', f'Error saving Image: {e}')

if __name__ == '__main__':
    root = tk.Tk()
    water_marker = WaterMarkerApp(root, 600, 800)
    root.mainloop()