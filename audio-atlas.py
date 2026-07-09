from breezypythongui import EasyFrame # import the EasyFrame class from the breezypythongui module
from tkinter import PhotoImage # convert the image to a ong file that is readable by easy frame 
from PIL import Image


# open the jpg file 
img = Image.open("Adele_30.jpg")
 #save as PNG 
img.save("Adele_30.png")

class audioAtlas(EasyFrame): #define the audioAtlas class inheriting from EasyFrame
    # EasyFrame is the main window container for your app that simplifies window creation, provides helper methods for adding widgets, and handles windiw layout automatically
    # breezypythongui is not a gui builder, editor, or development environment. 
    # Instead it SIMPLIFIES the UI AND EVENT MODEL FOR PROGRAMMERS by subclassing various classes in Python's tkinter framework
    
    def __init__(self): # sets up the window and labels 
       #app name  
        EasyFrame.__init__(self, title = "Audio Atlas", width= 300, height= 150) #initialize the EasyFrame
        self.setBackground("sky blue") # set the windows background color
        
        # the slogan 
        self.addLabel(text="Journey Through Sound!", row=0, column=0, columnspan=1,rowspan=1, sticky="NSEW") #add a welcome label
        # each type of window component has a default alignment of northwest because their labels frequently appear to the left of the data entry fields. 
        # The programmer can override the default alignment by including the "sticky" attribute when the label is added to the window.
        # The values of sticky are "NSEW" or any combo f "N", "S", "E", and "W". 
    
        #Load the PNG image 
        img = PhotoImage(file = "Adele_30.png")
        self.photoCover = img

        #Display the image 
        self.addLabel("", row=1, column=0)["image"] = img
       
        self.addButton("Play", row=1, column=0, command = self.playButton) #add the play button
        self.addButton("Pause", row=2, column=0, command = self.pauseButton) #add the pause button

        
    # define the method so that the buttons work
    def playButton(self): 
        print("Playing")

    def pauseButton(self): 
        print("Paused") 


if __name__ == "__main__":
    audioAtlas().mainloop() # create an instance of the audioAtlas class and start the main event loop 

































































































































































































































































































