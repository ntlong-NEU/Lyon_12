def normalize(text:str)->str:
    '''nomalize....'''
    text_norm  = text.lower()
    for char in {'.',',','-','!','*',':',';'}:
        text_norm = text_norm.replace(char, ' ')
    return text_norm

def count_fre(text:str, normal=True)->dict:
    """Docstring 2....."""
    if normal:
        text = normalize(text)
    fre_words = {}
    for w in text.split():
        if w in fre_words:
            fre_words[w] += 1
        else:
            fre_words[w] = 1
    return fre_words

Data = [1,2,3,1,23,23,2,2,34,1]
print('The your module is imported')