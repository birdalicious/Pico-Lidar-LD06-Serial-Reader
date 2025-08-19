import serial;
import io;
import time;
import os;
import numpy as np
import matplotlib.pyplot as plt

running = True

def on_plot_close(event):
    global running
    running = False


if __name__ == '__main__' :

    plt.ion()
    plt.rcParams['figure.figsize'] = [10, 10]
    plt.rcParams['lines.markersize'] = 2.0  

    plt.xlim(-4,4)
    plt.ylim(-4,4)

    graph = plt.plot([], [], ".")[0]
    graph.figure.canvas.mpl_connect('close_event', on_plot_close)

    # configure the serial connections (the parameters differs on the device you are connecting to)
    with serial.Serial(port='COM6', baudrate=9600, timeout=1,
                    xonxoff=False, rtscts=False, dsrdtr=True) as s:
        
        angle = []
        distance = []

        while running:
            raw = s.readline().decode(errors='ignore').strip()
            if not raw:
                continue
            
            val1, val2 = raw.replace("[", "").replace("]", "").split(", ")

            angle.append(float(val1))
            distance.append(float(val2))

            if(len(angle) > 1000):
                graph.remove()
                npAngle = np.array(angle)
                npDistance = np.array(distance)

                x = np.sin(np.radians(npAngle)) * (npDistance / 1000.0)
                y = np.cos(np.radians(npAngle)) * (npDistance / 1000.0)
                

                graph = plt.plot(x,y,'b.')[0]
                plt.pause(0.00001)

                angle = []
                distance = []
