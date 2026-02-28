import cv2

image = cv2.imread('example.jpg')

cv2.namedWindow('Loaded Image', cv2.WINDOW_NORMAL) 

cv2.resizeWindow('Loaded Image', 900, 600) 

cv2.imshow('Loaded Image', image)

cv2.waitKey(0) 

print(f"Image Dimensions: {image.shape}") 

cv2.resizeWindow('Loaded Image', 700, 400)

cv2.imshow('Loaded Image', image)

cv2.waitKey(0) 

print(f"Image Dimensions: {image.shape}") 

cv2.resizeWindow('Loaded Image', 600, 300)

cv2.imshow('Loaded Image', image)

cv2.waitKey(0) 

cv2.destroyAllWindows()

print(f"Image Dimensions: {image.shape}") 