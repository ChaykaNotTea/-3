string = "asdfg"
def rever_srt(string):
    if len(string)<=1:
        return string
    return rever_srt(string[1:])+string[0]
result = rever_srt(string)
print(result)