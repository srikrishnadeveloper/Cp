"""Legacy-compatible Huffman coding example.

Canonical implementation lives in `algorithms.greedy`.
"""

from algorithms import huffman_codes, weighted_code_length


def huffman(frequencies):
    """Return prefix-free Huffman codes for a frequency mapping."""
    return huffman_codes(frequencies)


if __name__ == "__main__":
    frequencies = {"a": 5, "b": 9, "c": 12, "d": 13, "e": 16, "f": 45}
    codes = huffman(frequencies)
    print("codes:", codes)
    print("weighted length:", weighted_code_length(frequencies, codes))
