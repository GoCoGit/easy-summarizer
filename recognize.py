from funasr import AutoModel

model = AutoModel(model="paraformer-zh", vad_model="fsmn-vad", punc_model="ct-punc", disable_update=True)  # 中文模型示例

res = model.generate(input="./file/20250414093340.mp3")  # 部分模型支持直接 MP3
print(res)  # 输出文本