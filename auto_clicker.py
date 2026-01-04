import configparser
import os
import sys
import threading
import time

from pynput import keyboard, mouse
from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import QCloseEvent
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QFrame,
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
        self.setFixedSize(450, 520)

        self.running = False
        self.hotkey = keyboard.Key.f6
        self.config_file = "auto_clicker.ini"

        self.mouse_controller = mouse.Controller()
        self.keyboard_controller = keyboard.Controller()

        self.apply_windows11_style()
        self.build_ui()
        self.load_config()
        self.update_ui_visibility(self.action_type.currentIndex())
        self.start_hotkey_listener()

    def apply_windows11_style(self):
        """Aplica o estilo moderno do Windows 11"""
        self.setStyleSheet("""
            QWidget {
                background-color: #f3f3f3;
                color: #202020;
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 13px;
            }

            QLabel {
                background-color: transparent;
                color: #5f6368;
                font-weight: 500;
                padding: 2px 0px;
            }

            QLabel#titleLabel {
                background-color: transparent;
                color: #202020;
                font-size: 20px;
                font-weight: 600;
                padding: 8px 0px;
            }

            QLabel#statusLabel {
                background-color: #e8f0fe;
                color: #0067c0;
                border-radius: 8px;
                padding: 12px 16px;
                font-size: 14px;
                font-weight: 600;
            }

            QLabel#statusLabel[running="true"] {
                background-color: #e6f4ea;
                color: #137333;
            }

            QLineEdit {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                padding: 8px 10px;
                font-size: 13px;
                color: #202020;
            }

            QLineEdit:focus {
                border: 2px solid #0067c0;
                background-color: white;
            }

            QComboBox {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                padding: 8px 10px;
                padding-right: 35px;
                font-size: 13px;
                color: #202020;
            }

            QComboBox:hover {
                border: 2px solid #b0b0b0;
            }

            QComboBox:focus {
                border: 2px solid #0067c0;
            }

            QComboBox::drop-down {
                subcontrol-origin: padding;
                subcontrol-position: center right;
                width: 30px;
                border: none;
                background: transparent;
            }

            QComboBox::down-arrow {
                image: none;
                width: 0;
                height: 0;
            }

            QComboBox QAbstractItemView {
                background-color: white;
                border: 2px solid #e0e0e0;
                border-radius: 8px;
                selection-background-color: #e8f0fe;
                selection-color: #0067c0;
                padding: 4px;
            }

            QPushButton {
                background-color: #0067c0;
                color: white;
                border: none;
                border-radius: 8px;
                padding: 10px 20px;
                font-size: 13px;
                font-weight: 600;
            }

            QPushButton:hover {
                background-color: #0059b3;
            }

            QPushButton:pressed {
                background-color: #004c99;
            }

            QLineEdit:disabled,
            QComboBox:disabled,
            QPushButton:disabled {
                background-color: #f5f5f5;
                color: #9e9e9e;
                border: 2px solid #e8e8e8;
            }

            QFrame#card {
                background-color: white;
                border-radius: 12px;
                border: 1px solid #e0e0e0;
            }
        """)

    def build_ui(self):
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(16)

        # Título
        title = QLabel("⚡ Auto Clicker")
        title.setObjectName("titleLabel")
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        main_layout.addWidget(title)

        # Card de configurações
        config_card = QFrame()
        config_card.setObjectName("card")
        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(20, 10, 20, 20)
        card_layout.setSpacing(6)

        # Tipo de ação
        action_label = QLabel("Tipo de ação")
        card_layout.addWidget(action_label)

        self.action_type = QComboBox()
        self.action_type.addItems(["🖱️ Clique do mouse", "⌨️ Tecla do teclado", "🎭 Ambos"])
        card_layout.addWidget(self.action_type)

        # Espaçador após tipo de ação
        self.spacing_after_action = QWidget()
        self.spacing_after_action.setFixedHeight(8)
        self.spacing_after_action.setStyleSheet("background-color: transparent;")
        card_layout.addWidget(self.spacing_after_action)

        # Botão do mouse
        self.mouse_button_label = QLabel("Botão do mouse")
        card_layout.addWidget(self.mouse_button_label)

        self.mouse_button = QComboBox()
        self.mouse_button.addItems(["Esquerdo", "Meio", "Direito"])
        card_layout.addWidget(self.mouse_button)

        # Espaçador após botão do mouse
        self.spacing_after_mouse = QWidget()
        self.spacing_after_mouse.setFixedHeight(8)
        self.spacing_after_mouse.setStyleSheet("background-color: transparent;")
        card_layout.addWidget(self.spacing_after_mouse)

        # Tecla para pressionar
        self.key_label = QLabel("Tecla (quando aplicável)")
        card_layout.addWidget(self.key_label)

        self.key_input = QLineEdit()
        self.key_input.setPlaceholderText("Ex: a, space, enter")
        card_layout.addWidget(self.key_input)

        # Espaçador após tecla
        self.spacing_after_key = QWidget()
        self.spacing_after_key.setFixedHeight(8)
        self.spacing_after_key.setStyleSheet("background-color: transparent;")
        card_layout.addWidget(self.spacing_after_key)

        # Intervalo
        interval_label = QLabel("Intervalo (milissegundos)")
        card_layout.addWidget(interval_label)

        self.interval_input = QLineEdit("100")
        self.interval_input.setPlaceholderText("Ex: 100")
        card_layout.addWidget(self.interval_input)

        card_layout.addSpacing(8)

        # Atalho
        hotkey_label = QLabel("Tecla de atalho (iniciar/parar)")
        card_layout.addWidget(hotkey_label)

        hotkey_layout = QHBoxLayout()
        hotkey_layout.setSpacing(10)

        self.hotkey_input = QLineEdit("f6")
        self.hotkey_input.setPlaceholderText("Ex: f6")
        hotkey_layout.addWidget(self.hotkey_input, 2)

        self.set_hotkey_btn = QPushButton("Definir")
        self.set_hotkey_btn.clicked.connect(self.update_hotkey)
        hotkey_layout.addWidget(self.set_hotkey_btn, 1)

        card_layout.addLayout(hotkey_layout)

        config_card.setLayout(card_layout)
        main_layout.addWidget(config_card)

        # Status
        self.status_label = QLabel("⏸️ Status: Parado")
        self.status_label.setObjectName("statusLabel")
        self.status_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.status_label.setProperty("running", "false")
        main_layout.addWidget(self.status_label)

        # Conectar eventos para salvar configurações
        self.action_type.currentIndexChanged.connect(self.update_ui_visibility)
        self.action_type.currentIndexChanged.connect(self.save_config)
        self.mouse_button.currentIndexChanged.connect(self.save_config)
        self.key_input.textChanged.connect(self.save_config)
        self.interval_input.textChanged.connect(self.save_config)

        self.setLayout(main_layout)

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

            # Carregar botão do mouse
            mouse_button_index = settings.getint("mouse_button", 0)
            self.mouse_button.setCurrentIndex(mouse_button_index)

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

            # Carregar posição da janela
            window_x = settings.getint("window_x", -1)
            window_y = settings.getint("window_y", -1)
            if window_x >= 0 and window_y >= 0:
                self.move(window_x, window_y)

    def save_config(self):
        config = configparser.ConfigParser()
        config["Settings"] = {
            "action_type": str(self.action_type.currentIndex()),
            "mouse_button": str(self.mouse_button.currentIndex()),
            "key": self.key_input.text(),
            "interval": self.interval_input.text(),
            "hotkey": self.hotkey_input.text(),
            "window_x": str(self.x()),
            "window_y": str(self.y())
        }

        with open(self.config_file, "w") as f:
            config.write(f)

    def closeEvent(self, a0: QCloseEvent | None):
        """Salva a posição da janela ao fechar"""
        self.save_config()
        if a0:
            a0.accept()

    def update_ui_visibility(self, index):
        # Mostrar botão do mouse se for "Clique do mouse" (0) ou "Ambos" (2)
        show_mouse = index == 0 or index == 2
        self.mouse_button_label.setVisible(show_mouse)
        self.mouse_button.setVisible(show_mouse)
        self.spacing_after_mouse.setVisible(show_mouse)

        # Mostrar tecla se for "Tecla do teclado" (1) ou "Ambos" (2)
        show_key = index == 1 or index == 2
        self.key_label.setVisible(show_key)
        self.key_input.setVisible(show_key)
        self.spacing_after_key.setVisible(show_key)

        # Ajustar altura da janela baseado na seleção
        height = 576 if self.action_type.currentIndex() == 2 else 520
        self.setFixedSize(450, height)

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
                # Usar QTimer para executar toggle na thread principal do Qt
                QTimer.singleShot(0, self.toggle)

        listener = keyboard.Listener(on_press=on_press)
        listener.daemon = True
        listener.start()

    def set_inputs_enabled(self, enabled):
        """Habilita ou desabilita todos os inputs e botões de configuração"""
        self.action_type.setEnabled(enabled)
        self.mouse_button.setEnabled(enabled)
        self.key_input.setEnabled(enabled)
        self.interval_input.setEnabled(enabled)
        self.hotkey_input.setEnabled(enabled)
        self.set_hotkey_btn.setEnabled(enabled)

    def toggle(self):
        if self.running:
            self.running = False
            self.status_label.setText("⏸️ Status: Parado")
            self.status_label.setProperty("running", "false")
            self.status_label.setStyleSheet("")
            self.apply_windows11_style()
            self.set_inputs_enabled(True)
        else:
            try:
                self.interval = float(self.interval_input.text()) / 1000.0
            except ValueError:
                QMessageBox.warning(self, "Erro", "Intervalo inválido")
                return

            # Armazenar os valores dos widgets antes de iniciar a thread
            # Isso evita problemas de acesso a widgets de outra thread
            self.cached_action_index = self.action_type.currentIndex()
            self.cached_mouse_button_index = self.mouse_button.currentIndex()
            self.cached_key_text = self.key_input.text().lower()

            # Atualizar UI ANTES de iniciar a thread para evitar conflitos
            self.status_label.setText("▶️ Status: Executando")
            self.status_label.setProperty("running", "true")
            self.status_label.setStyleSheet("")
            self.apply_windows11_style()
            self.set_inputs_enabled(False)

            self.running = True
            threading.Thread(target=self.run_action, daemon=True).start()

    def run_action(self):
        while self.running:
            # Usar os valores armazenados em cache ao invés de acessar os widgets
            action_index = self.cached_action_index

            # Clique do Mouse (0) ou Ambos (2)
            if action_index == 0 or action_index == 2:
                # Determinar qual botão do mouse usar
                mouse_button_index = self.cached_mouse_button_index
                if mouse_button_index == 0:
                    button = mouse.Button.left
                elif mouse_button_index == 1:
                    button = mouse.Button.middle
                else:
                    button = mouse.Button.right

                self.mouse_controller.click(button)

            # Tecla do Teclado (1) ou Ambos (2)
            if action_index == 1 or action_index == 2:
                key_text = self.cached_key_text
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
