import torch

print("=" * 60)
print("PyTorch Tensor 入门教程")
print("=" * 60)

# ===========================================================
# 第一章 创建Tensor
# ===========================================================

print("\n【第一章 创建Tensor】")

a = torch.tensor(5)
b = torch.tensor([1, 2, 3])
c = torch.tensor([
    [1, 2, 3],
    [4, 5, 6]
])

print("0维Tensor：", a)
print("1维Tensor：", b)
print("2维Tensor：", c)


# ===========================================================
# 第二章 shape 和 dim
# ===========================================================
#dim可以数最左侧有几个[，只是数字。shape是要一层一层剥下去，每层装几个
print("\n【第二章 shape 与 dim】")

print("a.shape =", a.shape)
print("a.dim() =", a.dim())

print("b.shape =", b.shape)
print("b.dim() =", b.dim())

print("c.shape =", c.shape)
print("c.dim() =", c.dim())

# ===========================================================
# 第三章 Python变量引用
# ===========================================================

print("\n【第三章 Python变量引用】")
#=在pytorch里面，不是复制的意思，而是让两个变量指向同一个地方
x = torch.tensor([1, 2, 3])
y = x

print("x =", x)
print("y =", y)

print("id(x) =", id(x))
print("id(y) =", id(y))

print("\n修改x[0] = 100")

x[0] = 100

print("x =", x)
print("y =", y)

print("因为x和y指向同一个Tensor对象。")

# ===========================================================
# 第四章 clone()
# ===========================================================

print("\n【第四章 clone()】")
a = torch.tensor([1, 2, 3])
b = a.clone()

print("修改前")

print("a =", a)
print("b =", b)

a[0] = 999

print("\n修改a以后")

print("a =", a)
print("b =", b)

print("clone() 会创建新的Tensor对象。")

# ===========================================================
# 第五章 Tensor索引
# ===========================================================

print("\n【第五章 Tensor索引】")

a = torch.tensor([
    [10,20,30],
    [40,50,60],
    [70,80,90]
])

print(a)

print("\na[0] =")
print(a[0])

print("\na[2][1] =")
print(a[2][1])

print("\na[:,0] =")
print(a[:,0])

print("\na[1,:] =")
print(a[1,:])

# ===========================================================
# 第六章 reshape()
# ===========================================================

print("\n【第六章 reshape】")

a = torch.tensor([
    [1,2,3],
    [4,5,6]
])

print("原Tensor：")
print(a)

print("shape =", a.shape)

b = a.reshape(3,2)

print("\nreshape(3,2)以后：")

print(b)

print("shape =", b.shape)

print("\n注意：reshape不会改变数据顺序，只改变形状。")

# ===========================================================
# 第七章 unsqueeze()
# ===========================================================

print("\n【第七章 unsqueeze】")

a = torch.tensor([1,2,3])

print("原shape：", a.shape)

print("\nunsqueeze(0)：")

b = a.unsqueeze(0)

print(b)

print(b.shape)

print("\nunsqueeze(1)：")

c = a.unsqueeze(1)

print(c)

print(c.shape)

# ===========================================================
# 第八章 图片Tensor
# ===========================================================

print("\n【第八章 图片Tensor】")

image = torch.randn(3,224,224)

print("一张RGB图片：")

print(image.shape)

batch = image.unsqueeze(0)

print("\n增加Batch以后：")

print(batch.shape)

print("""
解释：

3 ------ RGB三个通道

224 ---- 图片高度

224 ---- 图片宽度

增加Batch以后：

1 ------ 一张图片

3 ------ RGB

224 ---- 高

224 ---- 宽
""")

# ===========================================================
# 第九章 三维Tensor
# ===========================================================

print("\n【第九章 三维Tensor】")

a = torch.tensor([
    [
        [1,2],
        [3,4]
    ],
    [
        [5,6],
        [7,8]
    ]
])

print(a)

print("shape =", a.shape)

print("dim =", a.dim())

print("""
可以理解成：

第一页
1 2
3 4

第二页
5 6
7 8
""")

print("=" * 60)
print("Tensor基础结束！")
print("=" * 60)