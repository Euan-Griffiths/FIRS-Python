#Fits Operations
from astropy.io import fits # Import from the astropy libairy to be able to open local and online fits files
from astropy.visualization import make_lupton_rgb # Lupton rgb allows for multiimage stacking for the user to generate colour images

#Data Operations and visulisations
from numpy import array # Allows for the fast modification to the arrays due to the size of the arrays being between 500-20000 px wide


class mainBackend: # All backend operations for the project
    def __init__(self):
        pass


    def quitprogram(self): # Quits the program
        import sys
        sys.exit()

    def get_headers(self, file_path): # Opens the fits file and returns the data and header
        with fits.open(file_path) as self.hdul:
            self.info = self.hdul.info(output=False)
        return self.info
        
    def get_data(self, file_path, hdu_index): # Opens the fits file and returns the data and header
        with fits.open(file_path) as self.hdul:
            self.data = self.hdul[hdu_index].data
        self.active_data = self.data
        return True
    
    def data_render_Single_Image(self, Active_Data, MinValue, MaxValue, ColourMap):
        pass

    def data_render_Multi_Image(self, Active_Data, MinValue, MaxValue, ColourMap):
        pass

    def data_render_Histogram(self):
        self.numpy_array = array(self.active_data)
        self.numpy_array = self.numpy_array.flatten()
        return self.numpy_array