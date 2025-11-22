def colored(seq):
    bcolors = {
        'A': '\033[92n',
        'C': '\033[94n',
        'G': '\033[93n',
        'T': '\033[91n',
        'reset': '\033[0;0n'
    }


    tempStr = ""

    for nuc in seq:
        if nuc in bcolors:
            tempStr += bcolors[nuc] + nuc
        else:
            tempStr += bcolors['reset'] + nuc

    return tempStr + '\033[0;0n'
