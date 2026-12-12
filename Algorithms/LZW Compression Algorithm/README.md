# LZW Compression Algorithm

## Introduction
The LZW (Lempel-Ziv-Welch) compression algorithm is a lossless data compression technique that is widely used in various applications, such as GIF images and Unix compress commands. It works by creating a dictionary of substrings during the encoding process, allowing for efficient compression of repetitive data.

## Usage
Here is a simple example of how to use the LZW compression and decompression functions:


compressed = lzw_compress("ABABABABA")
print(compressed)  # Output: [65, 66, 256, 258]

decompressed = lzw_decompress(compressed)
print(decompressed)  # Output: "ABABABABA"


## Detailed Explanation
1. **Compression**: The `lzw_compress` function initializes a dictionary with all possible single-character strings. It reads the input string character by character, combining characters to form new substrings. If a substring is found in the dictionary, it continues to build the substring; if not, it adds the code for the current substring to the output and adds the new substring to the dictionary.
2. **Decompression**: The `lzw_decompress` function reconstructs the original string from the list of integer codes. It uses a similar dictionary initialization and processes each code, either retrieving the corresponding string from the dictionary or handling special cases where the code is not yet in the dictionary.

## Complexity Analysis
- **Time Complexity**: The average time complexity for both compression and decompression is O(n), where n is the length of the input string. This is due to the linear scan through the input data and the efficient dictionary lookups.
- **Space Complexity**: The space complexity is O(m), where m is the size of the dictionary, which can grow up to the number of unique substrings in the input data. In the worst case, this can be up to O(n) for very repetitive data.