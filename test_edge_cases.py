import numpy as np
import matplotlib.pyplot as plt

# Test case 1: Different subplot configurations
def test_different_configs():
    # 2x1 subplots
    fig, axes = plt.subplots(2, 1, sharex=True)
    x = np.arange(0.0, 2*np.pi, 0.01)
    y = np.sin(x)
    for ax in axes:
        ax.clear()
        ax.plot(x, y)
    plt.savefig('test_2x1.png')
    plt.close()

    # 1x2 subplots
    fig, axes = plt.subplots(1, 2, sharey=True)
    for ax in axes:
        ax.clear()
        ax.plot(x, y)
    plt.savefig('test_1x2.png')
    plt.close()

    # 3x3 subplots
    fig, axes = plt.subplots(3, 3, sharex=True, sharey=True)
    for ax in axes.flat:
        ax.clear()
        ax.plot(x, y)
    plt.savefig('test_3x3.png')
    plt.close()

# Test case 2: Mixed sharing
def test_mixed_sharing():
    fig = plt.figure()
    ax1 = fig.add_subplot(221)
    ax2 = fig.add_subplot(222, sharey=ax1)
    ax3 = fig.add_subplot(223, sharex=ax1)
    ax4 = fig.add_subplot(224, sharex=ax2, sharey=ax3)
    
    x = np.arange(0.0, 2*np.pi, 0.01)
    y = np.sin(x)
    
    for ax in [ax1, ax2, ax3, ax4]:
        ax.clear()
        ax.plot(x, y)
    plt.savefig('test_mixed_sharing.png')
    plt.close()

# Run all tests
test_different_configs()
test_mixed_sharing()