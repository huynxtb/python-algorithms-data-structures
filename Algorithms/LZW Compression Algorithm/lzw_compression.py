from typing import List

def lzw_compress(data: str) -> List[int]:
    # Initialize the dictionary with single-character strings
    dictionary = {chr(i): i for i in range(256)}
    current_code = 256
    current_string = ""
    compressed_data = []

    for symbol in data:
        combined_string = current_string + symbol
        if combined_string in dictionary:
            current_string = combined_string
        else:
            compressed_data.append(dictionary[current_string])
            dictionary[combined_string] = current_code
            current_code += 1
            current_string = symbol

    if current_string:
        compressed_data.append(dictionary[current_string])

    return compressed_data

def lzw_decompress(code: List[int]) -> str:
    # Initialize the dictionary with single-character strings
    dictionary = {i: chr(i) for i in range(256)}
    current_code = 256
    current_string = chr(code[0])
    decompressed_data = [current_string]

    for k in code[1:]:
        if k in dictionary:
            entry = dictionary[k]
        elif k == current_code:
            entry = current_string + current_string[0]
        else:
            raise ValueError("Invalid compressed code.")

        decompressed_data.append(entry)
        dictionary[current_code] = current_string + entry[0]
        current_code += 1
        current_string = entry

    return ''.join(decompressed_data)