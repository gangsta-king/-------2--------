name= input('Enter filename: ')
handle = open(name, 'r')

counts = dict()

for line in handle:
    words = line.split()
    if words[0] == '#':
        print(f'<h1>{" ".join(words[1:])}</h1>')
    if words[0] == '##':
        print(f'<h2>{" ".join(words[1:])}</h2>')
    if words[0] == '###':
        print(f'<h3>{" ".join(words[1:])}</h3>')
    if words[0] == '####':
        print(f'<h4>{" ".join(words[1:])}</h4>')
    if words[0] == '#####':
        print(f'<h5>{" ".join(words[1:])}</h5>')
    if words[0] == '######':
        print(f'<h6>{" ".join(words[1:])}</h6>')