#带重叠度的字符串切分
from torch.onnx.symbolic_opset11 import chunk
from xarray.tests.test_backends import chunks


def split (text,chunk_size, overlap):
    if overlap >=chunk_size:
        raise ValueError("Overlap必须小于 Chunksize")
    step=chunk_size-overlap #计算每次步长
    chunks=[]

    for i in range (0,len(text),step):
        chunk =text[i:i+chunk_size]
        chunks.append( chunk)

        if i+chunk_size>=len( text):
            break
    return chunks

text="ABCDEFGH"
chunks= split(text ,3,1)
print(chunks)