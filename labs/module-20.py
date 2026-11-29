# Academy module 20: Computer vision
# A recycling app recognizing material categories in photos
import numpy as np
image=np.zeros((8,8));image[:,4:]=1
kernel=np.array([-1.,0.,1.])
edges=np.array([[np.dot(row[j:j+3],kernel) for j in range(6)] for row in image])
assert image.ravel().size==64 and edges.shape==(8,6)
print('Image shape:',image.shape,'Features:',image.size)
print('Shared edge-kernel output:',edges)
flipped=np.fliplr(image)
assert flipped.shape==image.shape
print('Augmentation preserves dimensions; label validity is task-specific.')
