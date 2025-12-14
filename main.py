import numpy as np
import matplotlib.pyplot as plt 
def plot_data(x, y, title="Data Plot", xlabel="X-axis", ylabel="Y-axis"):
    plt.figure(figsize=(10, 6))
    plt.plot(x, y, marker='o', linestyle='-', color='b')
    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)
    plt.grid(True)
    plt.show()
# Example usage
if __name__ == "__main__":
    x = np.linspace(0, 10, 100)
    y = np.sin(x)

    
    plot_data(x, y, title="Sine Wave", xlabel="Angle (radians)", ylabel="Sine Value1111")