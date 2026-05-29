import sqlite3 
import PIL.Image as Img 
import PIL.ImageEnhance as Enhance
from PyQt5.QtWidgets import QApplication, QMainWindow, QTableWidgetItem

db_name = 'database.db'


def load_data_for_combobox(comboBox):
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        cursor.execute("SELECT NAME FROM Materials")
        rows = cursor.fetchall()

        comboBox.clear()

        for row in rows:
            comboBox.addItem(row[0])

        cursor.close()
        conn.close()

    except sqlite3.Error as e:
        print("Ошибка при работе с базой данных:", e)


def update_labels(form):
    selected_item = form.comboBox.currentText()

    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        cursor.execute("SELECT PORE_AREA_MEAN, PORE_AREA_STD, POROUS_MEAN, POROUS_STD FROM Materials WHERE NAME=?", (selected_item,))
        row = cursor.fetchone()

        form.label_6.setText(f'площадь поры: {row[0]}')
        form.label_7.setText(f'откл: {row[1]}')
        form.label_8.setText(f'пористость: {row[2]}')
        form.label_9.setText(f'откл: {row[3]}')

        cursor.close()
        conn.close()

    except sqlite3.Error as e:
        print("Ошибка при работе с базой данных:", e)


def load_materials_data(table_widget):
    try:
        conn = sqlite3.connect(db_name)
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM Materials")
        rows = cursor.fetchall()

        table_widget.setRowCount(len(rows))
        # table_widget.setColumnCount(len(rows[0]))

        for i, row in enumerate(rows):
            for j, value in enumerate(row):
                item = QTableWidgetItem(str(value))
                table_widget.setItem(i, j, item)

        cursor.close()
        conn.close()

    except sqlite3.Error as e:
        print("Ошибка при работе с базой данных:", e)


def add_material(form):
        material_name = form.text_edit_material_name.toPlainText()
        material_area = form.text_edit_material_area.toPlainText()
        material_area_std = form.text_edit_material_area_std.toPlainText()
        material_porous = form.text_edit_material_porous.toPlainText()
        material_porous_std = form.text_edit_material_porous_std.toPlainText()

        data = [material_name, 
                material_area, 
                material_area_std, 
                material_porous, 
                material_porous_std]
        
        if all(field.strip() for field in data):
            try:
                material_area = float(material_area)
                material_area_std = float(material_area_std)
                material_porous = float(material_porous)
                material_porous_std = float(material_porous_std)

                connect = sqlite3.connect(db_name)
                cursor = connect.cursor()

                cursor.execute("""INSERT INTO Materials(NAME, PORE_AREA_MEAN, PORE_AREA_STD, POROUS_MEAN, POROUS_STD)
                                  VALUES (?, ?, ?, ?, ?)""",
                               (material_name, material_area, material_area_std, material_porous, material_porous_std))
                
                connect.commit()
                connect.close()

                # load_materials_data(form.tableWidget)

                form.text_edit_material_name.clear()
                form.text_edit_material_area.clear()
                form.text_edit_material_area_std.clear()
                form.text_edit_material_porous.clear()
                form.text_edit_material_porous_std.clear()
            except Exception as e:
                print(e)
        else:
            print("Не все поля заполнены")


def delete_material(form):
    index = form.text_edit_material_id.toPlainText()
    try:
        index = int(index)
        connect = sqlite3.connect(db_name)
        crsr = connect.cursor()

        crsr.execute('DELETE FROM Materials WHERE ID=?', (index,))

        connect.commit()
        connect.close()

        # load_materials_data(form)
            
        form.text_edit_material_id.clear()
    except Exception as e:
        print(e)