TRUTH = {
    "G": "C",
    "C": "G",
    "T": "A",
    "A": "U"
}

def main():
    pass


def to_rna(dna_strand):
    letters = []
    for letter in dna_strand:
        letters.append(TRUTH[letter])

    return "".join(letters)


if __name__ == "__main__":
    main()
