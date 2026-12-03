import matplotlib.pyplot as plt
import matplotlib.dates as mdates
from datetime import datetime, timedelta
import numpy as np

def test_year_offset():
    # Test case 1: Less than a year, single year
    initial = datetime(2021, 2, 14, 0, 0, 0)
    time_array = [initial + timedelta(days=x) for x in range(1, 150)]
    data = list(range(1, 150))

    fig, ax = plt.subplots()
    ax.plot(time_array, data) 
            
    locator = mdates.AutoDateLocator()
    formatter = mdates.ConciseDateFormatter(locator)

    ax.grid(True)
    ax.set_ylabel("Temperature ($\degree$C)")
    ax.xaxis.set_major_locator(locator)   
    ax.xaxis.set_major_formatter(formatter)
    fig.autofmt_xdate()

    plt.savefig('/repo/test_single_year.png')
    plt.close(fig)

    # Test case 2: Less than a year, multiple years
    initial1 = datetime(2021, 2, 14, 0, 0, 0)
    initial2 = datetime(2022, 3, 15, 0, 0, 0)
    time_array1 = [initial1 + timedelta(days=x) for x in range(1, 50)]
    time_array2 = [initial2 + timedelta(days=x) for x in range(1, 50)]
    time_array = time_array1 + time_array2
    data = list(range(1, 100))

    fig, ax = plt.subplots()
    ax.plot(time_array, data) 
            
    locator = mdates.AutoDateLocator()
    formatter = mdates.ConciseDateFormatter(locator)

    ax.grid(True)
    ax.set_ylabel("Temperature ($\degree$C)")
    ax.xaxis.set_major_locator(locator)   
    ax.xaxis.set_major_formatter(formatter)
    fig.autofmt_xdate()

    plt.savefig('/repo/test_multi_year.png')
    plt.close(fig)

if __name__ == "__main__":
    test_year_offset()
