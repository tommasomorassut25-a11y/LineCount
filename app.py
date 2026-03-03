def count_lines_in_file(filename: str) -> int:
    """Return the number of lines in the given file.

    This version reads all lines into a list and returns its length.
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            lines = f.readlines()
            return len(lines)
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return 0


def count_words_in_file(filename: str) -> int:
    """Return the total number of words in the given file.

    This implementation reads the entire content and splits on whitespace.
    """
    try:
        with open(filename, "r", encoding="utf-8") as f:
            content = f.read()
            words = content.split()
            return len(words)
    except FileNotFoundError:
        print(f"File not found: {filename}")
        return 0


def main():
    input_filename = "input.txt"
    total_lines = count_lines_in_file(input_filename)
    total_words = count_words_in_file(input_filename)
    print(f"Numero totale di righe: {total_lines}")
    print(f"Numero totale di parole: {total_words}")


if __name__ == "__main__":
    main()
