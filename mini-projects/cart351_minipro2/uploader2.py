# tutorial from tutorialspoint.com
from PIL import Image, ImageDraw, ImageFont #pillow
import os #operating system

#characters used for ASCII
#suggested order is darker to lighter characters
ASCII_CHARS = [ "@", "#", "$", "%", "^", "&", "!", "*", ";", ":", ",", "."]

#resizing image
def resize_image(image, new_width=55):
    #gets the original dimensions
    (original_width, original_height) = image.size
    #aspect ratio
    aspect_ratio = original_height / float(original_width)
    #new height
    new_height = int(aspect_ratio * new_width)
    #returns resize
    return image.resize((new_width, new_height))

#grayscale the image
def grayscale(image):
    return image.convert('L') #converts it to 8-bit grayscale

#pixels to ascii
def pixels_to_ascii(image, range_width=25): #value makes the ascii darker or light
    #extracting pizel data
    pixels = list(image.getdata())

    ascii_chars = [ASCII_CHARS[pixel_value // range_width] for pixel_value in pixels]

    return "".join(ascii_chars) #joining

#image to ascii
def image_to_ascii(image, new_width=25):
    #resizes the image
    image = resize_image(image, new_width)

    #grayscales the image
    image = grayscale(image)

    #pixelfies the image
    ascii_string = pixels_to_ascii(image)
    
    #splits a line of characters into rows to show it
    ascii_lines = [ascii_string[i:i + new_width] for i in range(0, len(ascii_string), new_width)]

    return "\n".join(ascii_lines)

#reconvert the ascii to image to save it properly
#ascii to image
#adding variable for background colour
def ascii_to_image(ascii_art, font_size=10, bg_clr="pink", font_clr="black"):
    #need to assign a font bc it used to be text
    #chose default but can edit to font of choice
    font = ImageFont.load_default(size=font_size)

    #splitting art into lines
    lines = ascii_art.split("\n")

    #assigns pixel dimensions of each character
    #neccesary to determine image dimension
    char_width = 6
    char_height = 11

    #image dimensions based on characters and lines
    #len function = returns the number of lines 
    width = len(lines[0]) * char_width #takes the first line specifically
    height = len(lines) * char_height

    #TODO let the user pick colour ?
    #creates an image with chosen colour
    image = Image.new("RGB", (width, height), bg_clr)
    draw = ImageDraw.Draw(image)

    #ascii chars in chosen colour
    draw.text((0, 0), ascii_art, font=font, fill=font_clr) #black or white?

    return image


#converting gif to ascii
def convert_gif_to_ascii(gif_filepath, output_width=50, bg_clr="pink", font_clr="black"):

    #opens uploaded gif file
    gif = Image.open(gif_filepath)

    #arrays to store data
    #stores each frame of ascii art
    frames = []
    #stores the converted images
    gif_frames = []

    #for loop -> each frame from the uploaded gif
    for frame_number in range(gif.n_frames):
        gif.seek(frame_number)

        #converts into standard RGB
        #necesasry because gifs have limited colour ranges
        frame = gif.convert("RGB")

        #saves result into ascii art
        ascii_art = image_to_ascii(frame, output_width)

        #stores ascii art in frames list
        frames.append(ascii_art)

        #makes the text into image
        ascii_image = ascii_to_image(ascii_art, bg_clr = bg_clr, font_clr = font_clr)

        #stores image into gif frames
        gif_frames.append(ascii_image)

    #saves output as an animated gif
    output_file = os.path.splitext(gif_filepath)[0] + '_ascii.gif'

    with open(output_file, "wb") as f:
        gif_frames[0].save(
        f,
        format="GIF",
        save_all=True,
        append_images=gif_frames[1:],
        duration=gif.info.get("duration", 100), #same frame duration as uploaded
        loop=0 #makes it loop without stopping
    )

    return frames #important that its frames and not output file !

#example to test that it works
# convert_image_to_ascii('catgif.gif', 50) #add file name of choice