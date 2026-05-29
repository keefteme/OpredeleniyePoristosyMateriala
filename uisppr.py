from PyQt5 import uic, QtWidgets, QtCore
from PyQt5.QtWidgets import QApplication


from DSS_porosity import (
                            load_data_for_combobox, 
                            update_labels,
                            load_materials_data,
                            add_material,
                            delete_material,
                        )

from image_control import (
                            set_image,
                            update_label_10,
                            update_label_12,
                           )


def set_second_window():
    global second_window
    second_window = SecondWindow()

    second_form = SecondForm()
    second_form.setupUi(second_window)

    return second_form


def open_second_window():
    load_materials_data(second_form.tableWidget)
    second_window.show()


def second_form_logic():     
    second_form.pushButton.clicked.connect(lambda: add_material(second_form))
    second_form.pushButton.clicked.connect(lambda: 
                                           load_materials_data(second_form.tableWidget))

    second_form.pushButton_2.clicked.connect(lambda: delete_material(second_form))
    second_form.pushButton_2.clicked.connect(lambda: 
                                           load_materials_data(second_form.tableWidget))


def sliders_settings():
    form.contrastSlider.setRange(-200, 200)
    form.contrastSlider.setValue(10)

    form.brightSlider.setRange(0, 70)
    form.brightSlider.setValue(10)

    form.sharpSlider.setRange(-200, 200)
    form.sharpSlider.setValue(10)


def slider_connect():
    form.contrastSlider.valueChanged.connect(lambda: update_label_10(form))
    form.contrastSlider.valueChanged.connect(lambda: update_label_12(form))

    form.brightSlider.valueChanged.connect(lambda: update_label_10(form))
    form.sharpSlider.valueChanged.connect(lambda: update_label_10(form))
    

if __name__ == '__main__':
    Form, Window = uic.loadUiType("uisppr.ui") 
    app = QApplication([]) 
    window = Window() 
    form = Form() 
    form.setupUi(window) 

    load_data_for_combobox(form.comboBox)
    set_image(form)

    form.comboBox.currentIndexChanged.connect(lambda: update_labels(form))
    form.comboBox.currentIndexChanged.connect(lambda: set_image(form))
    form.comboBox.currentIndexChanged.connect(lambda: update_label_12(form))

    # второе окно
    SecondForm, SecondWindow = uic.loadUiType("uibd.ui")
    second_form = set_second_window()
    second_form_logic()

    update_label_12(form)
    
    form.pushButton_2.clicked.connect(open_second_window)

    sliders_settings()
    slider_connect()

    window.show() 

    app.exec_()