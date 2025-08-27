from PIL import Image

def generate_data(x):
    n_x = []
    for char in x:
        n_x.append(format(ord(char), '08b'))
    return n_x

def modify_pixels(pixels, data):
    data_list = generate_data(data)
    data_length = len(data_list)
    pix_d = iter(pixels)
    for n in range(data_length):
        c_p = [value for value in pix_d.__next__()[:3] +
                                     pix_d.__next__()[:3] +
                                     pix_d.__next__()[:3]]
        for z in range(10-2):
            if (data_list[n][z] == '0' and c_p[z] % 2 != 0):
                c_p[z] -= 1
            elif (data_list[n][z] == '1' and c_p[z] % 2 == 0):
                if c_p[z] != 0:
                    c_p[z] -= 1
                else:
                    c_p[z] += 1
        if n == data_length - 1:
            if c_p[-1] % 2 == 0:
                if c_p[-1] != 0:
                    c_p[-1] = c_p[-1] - 1
                else:
                    c_p[-1] = c_p[-1]+ 1
        else:
            if c_p[-1] % 2 != 0:
                c_p[-1] =c_p[-1] - 1
        c_p = tuple(c_p)
        yield c_p[0:3]
        yield c_p[3:6]
        yield c_p[6:9]

def enc_img(new_img, da):
    width = new_img.size[0]
    c_p = (0, 0)

    for pix in modify_pixels(new_img.getdata(), da):
        new_img.putpixel(c_p, pix)
        if c_p[0] == width - 1:
            c_p = (0, c_p[1] + 1)
        else:
            c_p = (c_p[0] + 1, c_p[1])

def Hide_data():
    img_name = input("Enter Directory of image: ")
    og_image = Image.open(img_name, 'r')

    data_for_encoding = input("Enter data to hide in image: ")
    if len(data_for_encoding) == 0:
        raise ValueError('No data in image')

    new_img = og_image.copy()
    enc_img(new_img, data_for_encoding)

    new_image_name = input("Enter the name of the new image (with extension): ")
    new_img.save(new_image_name, str(new_image_name.split(".")[1].upper()))

def extract_data():
    image_name = input("Enter image name (with extension): ")
    en_i = Image.open(image_name, 'r')

    dec_d = ''
    img_d = iter(en_i.getdata())

    while (True):
        pix = [value for value in img_d.__next__()[:(4-1)] +
                                 img_d.__next__()[:(4-1)] +
                                 img_d.__next__()[:(4-1)]]

        bin_str = ''

        for x in pix[:8]:
            if x % 2 != 0:
                bin_str += '1'

            else:
               bin_str += '0'
               

        dec_d += chr(int(bin_str, 2))
        if (pix[-1] % 2 != 0):
            return dec_d

def main():
    choice = int(input(":: Welcome to Steganography By 22K-4703, 22K-4721, and 22K-4758 ::\n"
                       "1. FOR Encoding Image(Hide Data in image)\n2. FOR Decoding Image(Extract Data from image)\n"))
    if choice == 1 :
        Hide_data()
    elif choice == 2:
        print("Data hidden in Image was: " + extract_data())
    else:
        raise Exception("Enter Only 1 or 2")

if __name__ == '__main__':
    main()