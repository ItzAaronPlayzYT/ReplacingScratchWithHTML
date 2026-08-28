from PIL import Image


# Convert text/hex to binary string
def hex_to_bin(hex_str):
  return "".join(format(ord(c), "08b") for c in hex_str)


# Hide function
def hide_data(image_path, secret_hex, output_path):
  img = Image.open(image_path)
  binary_data = hex_to_bin(secret_hex) + "1111111111111110"  # End delimiter
  data_index = 0
  img_data = list(img.getdata())

  new_data = []
  for pixel in img_data:
    new_pixel = list(pixel)
    for color_channel in range(3):  # R, G, B
      if data_index < len(binary_data):
        # Clear last bit and set it to our secret bit
        new_pixel[color_channel] = (
            new_pixel[color_channel] & ~1
        ) | int(binary_data[data_index])
        data_index += 1
    new_data.append(tuple(new_pixel))

  img.putdata(new_data)
  img.save(output_path)
  print("Hidden successfully!")


# Usage
# hide_data('input.png', '48656c6c6f', 'output.png')
hide_data('Untitled design - 1.PNG', '5665727920436f6e666964656e742c4d756368204265747465722C576f7721','output.png');