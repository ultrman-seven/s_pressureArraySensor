import serial
import numpy as np
import matplotlib.pyplot as plt

COM_NAME = 'COM11'

dev = serial.Serial(COM_NAME,115200)

dev.read_all()

def get_data():
    dev.write(b'1')
    data = dev.read(64)
    arr = np.frombuffer(data, dtype=np.int32, count=16)
    mat = arr.reshape((4, 4))
    return mat


def init_plot():
    fig, ax = plt.subplots()
    im = ax.imshow(np.zeros((4, 4)), cmap="Blues", vmin=0, vmax=1000)  # 预设范围
    text_objs = [[ax.text(j, i, "0", ha="center", va="center", color="black")
                  for j in range(4)] for i in range(4)]
    plt.colorbar(im, ax=ax)
    return fig, ax, im, text_objs

def update_plot(im, text_objs, matrix):
    im.set_data(matrix)
    for i in range(4):
        for j in range(4):
            text_objs[i][j].set_text(str(matrix[i, j]))
    plt.draw()
    plt.pause(0.01)

fig, ax, im, text_objs = init_plot()

for _ in range(100):
    m = get_data()
    # print(m)
    update_plot(im, text_objs, m)

dev.close()
