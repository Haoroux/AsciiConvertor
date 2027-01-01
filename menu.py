import cv2
import AsciiConvertor

#Menu file mainly made by Claude
#AsciiConvertor Made by me

gscales = [""" .:-=+*#%@""",
           """@%#*+=:. """,
           """ .',;:clodxkO0KXNWM""",
           """ .`:,;'_^"\></-!~=)(|j?}{ ][ti+l7v1%yrfcJ32uIC$zwo96sngaT5qpkYVOL40&mG8*xhedbZUSAQPFDXWK#RNEHBM@"""
           ]

def ask_int(question, minimum, maximum):
    while True:
        answer = input(f"{question} ({minimum}-{maximum})\n")
        if answer.isdecimal() and minimum <= int(answer) <= maximum:
            return int(answer)
        print("Invalid number, try again.")

def cam_or_img():
    return ask_int("What would you like to convert?\n 1: your cam\n 2: an image\n", 1, 2)

def size(img):
    max_lines, max_col = img.shape[:2]
    lines = ask_int("How many lines?", 1, max_lines)
    col = ask_int("How many columns?", 1, max_col)
    return col, lines

def gray_scale():
    for number, scale in enumerate(gscales, start=1):
        print(f" {number}: {scale}")
    choice = ask_int("Which gray shade do you want?", 1, len(gscales))
    return gscales[choice - 1]

def load_image():
    while True:
        img = cv2.imread(input("Your image path:\n").strip(), cv2.IMREAD_COLOR)
        if img is not None:
            return img
        print("Can't read this image, check the path and the extension.")

def run_cam():
    cam = cv2.VideoCapture(0)
    try:
        ok, frame = cam.read()
        if not ok:
            print("Camera not found.")
            return

        col, lines = size(frame)
        used_gray_char = gray_scale()
        print("Press Ctrl+C to stop.")

        while True:
            ok, frame = cam.read()
            if not ok:
                break
            AsciiConvertor.img_convertor(frame, col, lines, used_gray_char)
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        cam.release()

def main():
    if cam_or_img() == 1:
        run_cam()
    else:
        img = load_image()
        col, lines = size(img)
        used_gray_char = gray_scale()
        AsciiConvertor.img_convertor(img, col, lines, used_gray_char)

if __name__ == "__main__":
    main()