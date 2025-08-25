import cv2
import numpy as np
import matplotlib.pyplot as plt
def display_image(title, image):
  """utility funtion to display an image"""
  plt.figure(figsize=(10, 10))
  if len(image.shape) == 2:
    plt.imshow(image, cmap='gray')
  else:
    plt.imshow(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
  plt.title(title)
  plt.axis('off')
  plt.show()
def interactive_edge_detection(image_path):
  image = cv2.imread(image_path)
  if image is None:
    print("Error: Could not load image.")
    return
  gray_image = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
  display_image("Original Image", gray_image)
  print("select an option")
  print("1. Canny Edge Detection")
  print("2. Sobel Edge Detection")
  print("3. Laplacian Edge Detection")
  print("4. gaussian smoothing")
  print("5. median filtering")
  print("6. exit")
  while True:
    choice = input("enter your choice: ")
    if choice == '1':
      sobelx =cv2.Sobel(gray_image, cv2.CV_64F, 1, 0, ksize=5)
      sobely = cv2.Sobel(gray_image, cv2.CV_64F, 0, 1, ksize=5)
      combined_sobel = cv2.bitwise_or(sobelx.astype(np.uint8), sobely.astype(np.uint8))
      display_image("Sobel Edge Detection", combined_sobel)
    elif choice == "2":
      print("ajust therehold value")
      lower_threshold = int(input("enter lower threshold value: "))
      upper_threshold = int(input("enter upper threshold value: "))
      edges = cv2.Canny(gray_image, lower_threshold, upper_threshold)
      display_image("Canny Edge Detection", edges)
    elif choice == "3":
      laplacian = cv2.Laplacian(gray_image, cv2.CV_64F)
      display_image("Laplacian Edge Detection",np.abs(laplacian).astype(np.uint8))
    elif choice == "4":
      print("ajust kernel size")
      kernel_size = int(input("enter kernel size: "))
      blurred_image = cv2.GaussianBlur(gray_image, (kernel_size, kernel_size), 0)
      display_image("Gaussian Smoothed Image", blurred_image)
    elif choice == "5":
      print("ajust kernel size")
      kernel_size = int(input("enter kernel size: "))
      median_blurred_image = cv2.medianBlur(gray_image, kernel_size)
      display_image("Median Filtered Image", median_blurred_image)
    elif choice == "6":
      print("exiting...")
      break
    else:
      print("invalid choice. please try again.")
interactive_edge_detection("img.jpg")