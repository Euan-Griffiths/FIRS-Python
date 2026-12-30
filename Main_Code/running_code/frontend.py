#Frontend libiaries
from pathlib import Path #for resolving file paths from the user
import sys #For platform detection to sort out title bar icon and window size for linux and windows systems
import os #For file path detection and opening local files
import tkinter.filedialog # Allows for the user to open local files from their computer
import tkinter as tk # Tkinter for the projects frontend for the user
from tkinter import ttk
from PIL import Image, ImageTk #Import pillow to resize images in Tkinter
from running_code.Backend.BackendCode import mainBackend #Import the backend code for the project
from matplotlib import pyplot as plt # Allows for the creation of the image and the rendering of frequancy spectra histograms
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg # Allows for the rendering of matplotlib figures into the tkinter window
from tkinterweb import HtmlFrame # Allows for the rendering of HTML files into the tkinter window for help and documentation

class FrontendMain: # All frontend rendering 
    def __init__(self):
        self.bk = mainBackend()
        #frontend global variables
        self.minval = 0
        self.maxval = 100
        self.selected_hdu_index = None
        self.darkColour = "#444"
        self.lightColour = "#DDD"
        self.darkmode = False
        self.colour = self.lightColour
        
        self.window = tk.Tk()
        
        
        
        #Tkinter window setup
        self.window.geometry("750x500")
        if sys.platform == "win32":
            self.window.state("zoomed")
            self.window.iconbitmap(str(Path(__file__).resolve().parents[1] / "SmallLogo.ico"))
        elif sys.platform == "linux":
            self.window.state("normal")
            # self.window.attributes('-zoomed', True) 
        self.window.configure(background=self.colour)

        
        #Creating the window menu bar
        self.Menubar = tk.Menu()
        
        # Adding the menu bar tab varibales
        self.file_menu = tk.Menu(self.Menubar)
        self.edit_menu = tk.Menu(self.Menubar)
        self.option_menu = tk.Menu(self.Menubar)
        
        #Adding the dropdown menues; File, Edit, Options
        self.Menubar.add_cascade(menu=self.file_menu,label="File")
        self.Menubar.add_cascade(menu=self.edit_menu,label="Edit")
        self.Menubar.add_cascade(menu=self.option_menu,label="Options")
        
        #Adding the options to the file menu
        self.file_menu.add_command(label="New", command=lambda:self.bk.createnewInstance())
        self.file_menu.add_command(label="Save File", command=None)
        self.file_menu.add_command(label="Open local File", command=lambda: self.openfile())
        self.file_menu.add_command(label="Open Web File", command=lambda: tkinter.simpledialog.askstring("Webfile", "Enter the URL of the web file:", initialvalue=None, show=None, parent=None))
        self.file_menu.add_command(label="Exit", command=lambda:quit())
        
        # Adding options to the Option menu
        self.option_menu.add_command(label="Dark Mode",command=lambda:self.DarkmodeConfig())
        self.option_menu.add_command(label="Help",command=lambda:self.help())
        
        # Placing the menu into the frame
        self.window.config(menu=self.Menubar)
        
        #creating the main window frame for the project
        
        self.frame1 = tk.Frame(self.window)
        
        self.height = self.window.winfo_height()
        self.height = int(self.height)
        self.scaledHeight = int(float(self.height) * 0.90)   
        if self.height < 500:
            self.scaledHeight = 450     
        # adding the onload image to the window
        
        logo_path = Path(__file__).resolve().parents[1] / "LargeLogoGrey.png"
        self.Image = Image.open(logo_path).convert('RGBA')
        self.scaledImage = self.Image.resize(
            (self.scaledHeight, self.scaledHeight)
        )
        self.img = ImageTk.PhotoImage(self.scaledImage)
        self.imageplace = tk.Label(self.frame1, image=self.img)
        self.imageplace.config(background=self.colour)
        self.imageplace.grid(column=0,row=0)
        
        # adding bound sliders for image rendering
        
        self.maxbound = tk.Scale(self.frame1,from_=self.minval, to=self.maxval, orient="horizontal")
        self.maxbound.grid(row=1,column=0)
        self.maxbound.config(background=self.colour)
        
        #Config for frame 1
        
        self.frame1.config(background=self.colour)
        self.frame1.grid(row=0)
        
        #creating the bottom bar for the application 
        self.frame2 = tk.Frame(self.window)
        
        self.frame2.grid(row=1)
        self.window.mainloop()
    
    def Create_New_Instance(self):
        pass
    
    def DarkmodeConfig(self): # Sets the screen to dark mode
        
        if self.darkmode == False:
            self.darkmode= True
            self.colour = self.darkColour
        else:
            self.darkmode = False
            self.colour = self.lightColour
            
        self.window.config(background=self.colour)
        self.imageplace.config(background=self.colour)
        self.maxbound.config(background=self.colour)
        self.frame1.config(background=self.colour)
       
    def main(self):
        pass

    def openfile(self): #Implements the frontend logic for opening a file and selectors for opeing a file
        try: # Gets the documents path for the user or defaults to the root directory if the documents path cannot be found
            self.documents_path = os.path.join(os.path.join(os.environ['USERPROFILE']),'Documents')
        except:
            self.documents_path = '/'

        self.path = tk.filedialog.askopenfilename(initialdir = self.documents_path,title = "Select a File",filetypes = (("FITS files", "*.fits*"),("all files","*.*")))
        if not self.path:
            return

        self.selected_hdu_index = None

        self.hdul = self.bk.get_headers(self.path)

        self.fileselect = tk.Toplevel()
        self.fileselect.title("Select Header of image to render")
        self.fileselect.transient(self.window)
        self.fileselect.grab_set()

        tk.Label(self.fileselect, text="choose the Header to render").grid(
            row=0, column=0, padx=10, pady=(10, 4), sticky="w"
        )
        #wants pos 0, 1, 2, 3, 5 as info selectors 0 is index 1 is name 2 is type 5 is dimensions 
        self.string_list_of_headers = []
        for hdu in self.hdul:
            hdu_string = str(hdu[0])+" "+str(hdu[1])+" "+str(hdu[2])+" "+str(hdu[3])+" "+str(hdu[5])
            self.string_list_of_headers.append(hdu_string)
        selected_header = tk.StringVar(
            self.fileselect, value=self.string_list_of_headers[0]
        )
        tk.OptionMenu(
            self.fileselect, selected_header, *self.string_list_of_headers
        ).grid(row=1, column=0, padx=10, pady=(4, 10), sticky="w")

        tk.Button(self.fileselect, text="Render a single layer image", command=lambda: self.bounds_and_cmap(selected_header.get())).grid(row=2, column=0, padx=10, pady=(4, 10), sticky="w")
        tk.Button(self.fileselect, text="Render a multi layer-image").grid(row=3, column=0, padx=10, pady=(4, 10), sticky="w")

    def bounds_and_cmap(self, selected_header_string): 

        #terminates the last window and gets sets up the backend for the next stages
        self.fileselect.destroy()
        self.selected_hdu_index = self.string_list_of_headers.index(selected_header_string)
        self.bk.get_data(self.path, self.selected_hdu_index)


        formated_data = self.bk.data_render_Histogram()
        fig, ax = plt.subplots()
        ax.hist(formated_data, bins=100, color='blue', alpha=0.7)
        ax.set_yscale("log") # makes data easier to read as there is tradionally one high peak and a long tail of low values in the data.
        ax.set_xlabel("Pixel Value")
        ax.set_ylabel("Frequency (log scale)")

        self.set_bounds_window = tk.Toplevel() #Sets up the next section of user dialog.
        self.set_bounds_window.title("Set Bounds and Colour Map")

        self.colourmap_list = ["viridis", "plasma", "inferno", "magma", "cividis", "Greys", "Purples", "Blues", "Greens", "Oranges", "Reds", "YlOrBr", "YlOrRd", "OrRd", "PuRd", "RdPu", "BuPu", "GnBu", "PuBu", "YlGnBu", "PuBuGn", "BuGn", "YlGn"]

        selected_colourmap = tk.StringVar(self.set_bounds_window, value=self.colourmap_list[0])
        tk.Label(self.set_bounds_window, text="choose the Colour Map to render").grid(row=0, column=0, padx=10, pady=(10, 4), sticky="w")
        tk.OptionMenu(self.set_bounds_window, selected_colourmap, *self.colourmap_list).grid(row=0, column=1, padx=10, pady=(4, 10), sticky="w") #dropdown menu for the user to selct the colour map they want to render the image in.

        tk.Label(self.set_bounds_window, text="Set the minimum and maximum bounds for the image").grid(row=1, column=0, padx=10, pady=(10, 4), sticky="w")

        canvas = FigureCanvasTkAgg(fig, master=self.set_bounds_window) #Places the histogram into the tkinter window for the user to view and select bounds from.
        canvas.draw()
        canvas.get_tk_widget().grid(row=2, columnspan=2, padx=10, pady=(10, 4), sticky="w")

        self.min_bound_label = tk.Label(self.set_bounds_window, text="Minimum Bound:")
        self.min_bound_label.grid(row=3, column=0, padx=10, pady=(4, 10), sticky="w")
        self.min_bound_entry = tk.Scale(self.set_bounds_window, from_=formated_data.min(), to_=formated_data.max(), orient="horizontal")
        self.min_bound_entry.grid(row=3, column=1, padx=10, pady=(4, 10), sticky="ew")

        self.max_bound_label = tk.Label(self.set_bounds_window, text="Maximum Bound:")
        self.max_bound_label.grid(row=4, column=0, padx=10, pady=(4, 10), sticky="w")
        self.max_bound_entry = tk.Scale(self.set_bounds_window, from_=formated_data.min(), to_=formated_data.max(), orient="horizontal")
        self.max_bound_entry.grid(row=4, column=1, padx=10, pady=(4, 10), sticky="ew")

        tk.Button(self.set_bounds_window, text="Render Image", command=lambda: self.validate_selection(selected_colourmap.get(),self.min_bound_entry.get(), self.max_bound_entry.get())).grid(row=5, column=0, padx=10, pady=(4, 10), sticky="w")

    def validate_selection(self, selected_colourmap, min_bound, max_bound):
        if min_bound >= max_bound:
            tk.messagebox.showerror("Invalid Bounds", "Minimum bound must be less than maximum bound.")
            return
        self.set_bounds_window.destroy()
        self.render_image(selected_colourmap, min_bound, max_bound)

    def render_image(self, selected_colourmap, min_bound, max_bound):
        pass

    def help(self):
        helpframe = tk.Toplevel(self.window, width=1000, height=800)
        html_frame = HtmlFrame(helpframe, horizontal_scrollbar="auto")
        html_frame.load_file(str(Path(__file__).resolve().with_name("help.html")))
        html_frame.pack(fill="both", expand=True)