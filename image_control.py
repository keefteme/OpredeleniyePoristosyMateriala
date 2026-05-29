from PIL import Image, ImageEnhance

from PyQt5.QtGui import QImage, QPixmap
import numpy as np 
import cv2


def set_image(form):
    index = form.comboBox.currentIndex()

    if index == -1:
        pixmap = QPixmap(f"img/1.jpg")
    elif index > 5:
        pixmap = QPixmap(f"img/5.jpg")
    else:
        pixmap = QPixmap(f"img/{index + 1}.jpg")

    form.label_11.setPixmap(pixmap)
    form.label_10.setPixmap(pixmap)



def update_label_10(form):
    # Получаем изображение из label_11
    image = form.label_11.pixmap().toImage()
    width = image.width()
    height = image.height()
    bytes_per_line = image.bytesPerLine()

    # Преобразуем QImage в массив байтов
    buffer = image.bits().asarray(bytes_per_line * height)

    # Создаем объект Image из массива байтов
    pil_image = Image.frombytes("RGBA", (width, height), buffer, "raw", "BGRA")

    # Применяем изменения контрастности, яркости и резкости
    contrast = form.contrastSlider.value() / 10
    brightness = form.brightSlider.value() / 10
    sharpness = form.sharpSlider.value() / 10

    enhanced_image = ImageEnhance.Contrast(pil_image).enhance(contrast)
    enhanced_image = ImageEnhance.Brightness(enhanced_image).enhance(brightness)
    enhanced_image = ImageEnhance.Sharpness(enhanced_image).enhance(sharpness)

    # Преобразуем объект Image в массив байтов
    img_bytes = enhanced_image.tobytes()

    # Создаем объект QImage из массива байтов
    qimage = QImage(img_bytes, width, height, QImage.Format_RGBA8888)

    # Преобразуем изображение в QPixmap и обновляем label_10
    pixmap = QPixmap.fromImage(qimage)
    form.label_10.setPixmap(pixmap)


def explore(image):
    # Дополнительная обработка шумов
    image = np.copy(image)
    blured = cv2.GaussianBlur(image, (5, 5), 0)
    
    # Конвертация BGR в HSV
    hsv = cv2.cvtColor(blured, cv2.COLOR_BGR2HSV)
    lower_black = np.array([0, 0, 0])
    upper_black = np.array([120, 120, 120])
    
    # Определение маски для обнаружения контуров пор
    mask = cv2.inRange(hsv, lower_black, upper_black)
    
    # Получение контуров
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_NONE)
    good_contours = []
    bad_contours = []
    area_c = 0
    
    # Находим поры и подсчитываем общую площадь пор
    for contour in contours:
        area = cv2.contourArea(contour)
        area_c += area
        
        if 100 <= area <= 1000:  # Примерное условие для классификации пор
            good_contours.append(contour)
        else:
            bad_contours.append(contour)
    
    area_c = area_c / (image.shape[0] * image.shape[1])  # Вычисление пористости
    
    # Выделение пор зеленым и красным цветом
    image_with_contours = cv2.drawContours(np.copy(image), good_contours, -1, (0, 255, 0), 3)
    image_with_contours = cv2.drawContours(image_with_contours, bad_contours, -1, (255, 0, 0), 3)
    
    return image_with_contours, area_c, len(bad_contours)

# Пример использования функции explore и отображения результата на label_12
def update_label_12(form):
    # Получаем изображение из label_11
    image = form.label_11.pixmap().toImage()
    width = image.width()
    height = image.height()
    bytes_per_line = image.bytesPerLine()

    # Преобразуем QImage в массив байтов
    buffer = image.bits().asarray(bytes_per_line * height)

    # Создаем объект Image из массива байтов
    pil_image = Image.frombytes("RGBA", (width, height), buffer, "raw", "BGRA")

    # Вызываем функцию explore
    explored_image, porosity, bad_contours_count = explore(pil_image)

    porosity_text = f'Пористость = {porosity} (в норме)' if 0.3 <= porosity <= 0.5 else f'Пористость = {porosity} (не в норме)'
    form.label_13.setText(porosity_text)
    form.label_2.setText(f'Кол-во пор,площадь которых превышает норму: {bad_contours_count}')

    img_bytes = explored_image.tobytes()

    # Создаем объект QImage из массива байтов
    qimage = QImage(img_bytes, width, height, QImage.Format_RGBA8888)

    pixmap = QPixmap.fromImage(qimage)
    form.label_12.setPixmap(pixmap)