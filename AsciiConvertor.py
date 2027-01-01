import cv2
import numpy as np

def img_to_monochrome(img): #takes an image and make it black and white
    mono_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return mono_img

def average_luminosity(img,col,lines):#takes an image and return a 2d list
    block_width = img.shape[1]//col
    block_height = img.shape[0]//lines

    average_luminosity_list = []

    for  y in range(lines):
        current_line_luminosity_average = []
        for x in range(col):
            block = img[y*block_height:(y+1)*block_height,x*block_width:(x+1)*block_width]
            block_average = np.mean(block)
            current_line_luminosity_average.append(block_average)

        average_luminosity_list.append(current_line_luminosity_average)

    return average_luminosity_list

def character_picker(l,characters):#Replaces the average to a determined character
    new_l = []
    
    for y in l:
        line_char = []
        for x in y:
            gray_character_index = round(x/255*(len(characters)-1))
            line_char.append(characters[gray_character_index])
        new_l.append(line_char)

    return new_l

def render(l):#Shows the new image in terminal
    for y in l:
        print("".join(y))

def img_convertor(img,col,lines,gray_scale):
    gray_image = img_to_monochrome(img)
    avg = average_luminosity(gray_image,col,lines)
    result = character_picker(avg, gray_scale)
    render(result)

# img_convertor(img,60,60,gscales[0])