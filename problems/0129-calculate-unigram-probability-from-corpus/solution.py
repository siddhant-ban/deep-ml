def unigram_probability(corpus: str, word: str) -> float:
    # Your code here
    tokens=corpus.split(" ")
    tokenlen = len(tokens)
    count=0
    for x in tokens:
        if x == word:
            count+=1
    output = round(count/tokenlen,4)
    return output
