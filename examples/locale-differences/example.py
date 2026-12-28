from opencc_py import converter


text = "鼠标、软件、打印机和服务器都连接到计算机网络。"

print(f"原文：{text}")
print()

for target in ["t", "tw", "tw2", "tw2g", "twp", "hk", "jp"]:
    convert = converter("cn", target)
    print(f"cn -> {target:<4} {convert(text)}")

print()
print("選擇建議：只轉字形用 t；臺灣產品介面多半用 tw2；法律、醫藥與新聞用 tw2g；面向香港使用者可用 hk。")
