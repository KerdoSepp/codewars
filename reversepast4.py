def spin_words(sentence):
    if len(str.split(sentence)) > 1:
        #sentence
        splitW = str.split(sentence)
        reversedW = []
        for word in splitW:
            if len(word) > 4:
                reversedW.append(word[::-1])
            else:
                reversedW.append(word)
        return " ".join(reversedW)
    else:
        #word
        if len(sentence) > 4:
            return sentence[::-1]
        else:
            return sentence



print(spin_words("Welcome"), "emocleW")
print(spin_words("to"), "to")
print(spin_words("CodeWars"), "sraWedoC")
print(spin_words("Hey fellow warriors"), "Hey wollef sroirraw")
print(spin_words("This sentence is a sentence"), "This ecnetnes is a ecnetnes")