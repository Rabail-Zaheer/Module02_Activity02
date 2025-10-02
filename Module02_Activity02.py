import cv2

# Load image
image = cv2.imread('example.jpg')

# Convert to grayscale
gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Resize to 224x224
resized_image = cv2.resize(gray_image, (224, 224))

# Show processed image
cv2.imshow('Processed Image', resized_image)

# Save if 's' is pressed
key = cv2.waitKey(0)
if key == ord('s'):
    cv2.imwrite('grayscale_resized_image.jpg', resized_image)
    print("Image saved as grayscale_resized_image.jpg")
else:
    print("Image not saved")

cv2.destroyAllWindows()
print(f"Processed Image Dimensions: {resized_image.shape}")
