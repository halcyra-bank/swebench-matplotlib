import matplotlib.pyplot as plt
import numpy as np

def test_empty_list():
    f, ax = plt.subplots()
    ax.xaxis.update_units(["a", "b"])
    ax.plot([], [])
    plt.close(f)

def test_empty_numpy_array():
    f, ax = plt.subplots()
    ax.xaxis.update_units(["a", "b"])
    ax.plot(np.array([]), np.array([]))
    plt.close(f)

def test_mixed_empty_data():
    f, ax = plt.subplots()
    ax.xaxis.update_units(["a", "b"])
    ax.plot([], np.array([]))
    plt.close(f)

def test_empty_with_other_data():
    f, ax = plt.subplots()
    ax.xaxis.update_units(["a", "b"])
    ax.plot([], [1, 2, 3])
    plt.close(f)

# Run the tests
test_empty_list()
test_empty_numpy_array()
test_mixed_empty_data()
test_empty_with_other_data()
print("All tests passed successfully!")
