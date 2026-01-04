import configparser
import os
import sys
import threading
import time

from pynput import keyboard, mouse
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class AutoClicker(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("Auto Clicker / Key Presser")
        self.setFixedSize(380, 230)

        self.running = False
        self.hotkey = keyboard.Key.f6
        self.config_file = "auto_clicker.ini"

        self.mouse_controller = mouse.Controller()
        self.keyboard_controller = keyboard.Controller()

        self.build_ui()
        self.load_config()
        self.start_hotkey_listener()

    def build_ui(self):
        layout = QVBoxLayout()

        # Tipo de ação
        self.action_type = QComboBox()
        self.action_type.addItems(["Clique do mouse", "Tecla do teclado", "Ambos"])

        # Tecla para pressionar
        self.key_input = QLineEdit()
        self.key_input.setPlaceholderText("Ex: a, space, enter")
        self.key_input.setDisabled(True)

        # Intervalo
        self.interval_input = QLineEdit("100")
        self.interval_input.setPlaceholderText("Intervalo em milissegundos")

        # Atalho
        self.hotkey_input = QLineEdit("f6")
        self.hotkey_input.setPlaceholderText("Tecla de atalho")

        self.set_hotkey_btn = QPushButton("Definir Atalho")
        self.set_hotkey_btn.clicked.connect(self.update_hotkey)

        # Status
        self.status_label = QLabel("Status: Parado")

        # Conectar eventos para salvar configurações
        self.action_type.currentIndexChanged.connect(
            lambda i: self.key_input.setDisabled(i == 0)
        )
        self.action_type.currentIndexChanged.connect(self.save_config)
        self.key_input.textChanged.connect(self.save_config)
        self.interval_input.textChanged.connect(self.save_config)

        layout.addWidget(QLabel("Ação:"))
        layout.addWidget(self.action_type)
        layout.addWidget(QLabel("Tecla (se aplicável):"))
        layout.addWidget(self.key_input)
        layout.addWidget(QLabel("Intervalo (milissegundos):"))
        layout.addWidget(self.interval_input)

        hotkey_layout = QHBoxLayout()
        hotkey_layout.addWidget(self.hotkey_input)
        hotkey_layout.addWidget(self.set_hotkey_btn)

        layout.addWidget(QLabel("Tecla de atalho (Iniciar/Parar):"))
        layout.addLayout(hotkey_layout)
        layout.addWidget(self.status_label)

        self.setLayout(layout)

    def load_config(self):
        if not os.path.exists(self.config_file):
            return

        config = configparser.ConfigParser()
        config.read(self.config_file)

        if "Settings" in config:
            settings = config["Settings"]

            # Carregar tipo de ação
            action_index = settings.getint("action_type", 0)
            self.action_type.setCurrentIndex(action_index)

            # Carregar tecla
            key_text = settings.get("key", "")
            self.key_input.setText(key_text)

            # Carregar intervalo
            interval = settings.get("interval", "100")
            self.interval_input.setText(interval)

            # Carregar atalho
            hotkey_name = settings.get("hotkey", "f6")
            self.hotkey_input.setText(hotkey_name)
            try:
                self.hotkey = getattr(keyboard.Key, hotkey_name.lower())
            except AttributeError:
                self.hotkey = keyboard.Key.f6

    def save_config(self):
        config = configparser.ConfigParser()
        config["Settings"] = {
            "action_type": str(self.action_type.currentIndex()),
            "key": self.key_input.text(),
            "interval": self.interval_input.text(),
            "hotkey": self.hotkey_input.text()
        }

        with open(self.config_file, "w") as f:
            config.write(f)

    def update_hotkey(self):
        key_name = self.hotkey_input.text().lower()
        try:
            self.hotkey = getattr(keyboard.Key, key_name)
            self.save_config()
            QMessageBox.information(self, "Atalho", f"Atalho definido para {key_name.upper()}")
        except AttributeError:
            QMessageBox.warning(self, "Erro", "Tecla inválida")

    def start_hotkey_listener(self):
        def on_press(key):
            if key == self.hotkey:
                self.toggle()

        listener = keyboard.Listener(on_press=on_press)
        listener.daemon = True
        listener.start()

    def toggle(self):
        if self.running:
            self.running = False
            self.status_label.setText("Status: Parado")
        else:
            try:
                self.interval = float(self.interval_input.text()) / 1000.0
            except ValueError:
                QMessageBox.warning(self, "Erro", "Intervalo inválido")
                return

            self.running = True
            self.status_label.setText("Status: Executando")
            threading.Thread(target=self.run_action, daemon=True).start()

    def run_action(self):
        while self.running:
            action_index = self.action_type.currentIndex()

            # Clique do Mouse (0) ou Ambos (2)
            if action_index == 0 or action_index == 2:
                self.mouse_controller.click(mouse.Button.left)

            # Tecla do Teclado (1) ou Ambos (2)
            if action_index == 1 or action_index == 2:
                key_text = self.key_input.text().lower()
                if key_text:
                    try:
                        key = getattr(keyboard.Key, key_text)
                    except AttributeError:
                        key = key_text

                    self.keyboard_controller.press(key)
                    self.keyboard_controller.release(key)

            time.sleep(self.interval)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AutoClicker()
    window.show()
    sys.exit(app.exec())
