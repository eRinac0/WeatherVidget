import sys

from PyQt6.QtCore import Qt, QTimer, QPoint
from PyQt6.QtWidgets import QApplication, QWidget, QLabel, QVBoxLayout

from weather import get_weather


CITY = "Munich"


class WeatherWidget(QWidget):

    def __init__(self):
        super().__init__()
        self.drag_position = QPoint()
        self.setWindowTitle("Weather")

        self.setFixedSize(260, 180)

        self.setWindowFlags(
            Qt.WindowType.FramelessWindowHint
            | Qt.WindowType.WindowStaysOnTopHint
        )

        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground)

        self.container = QWidget(self)
        self.container.setGeometry(0, 0, 260, 180)

        self.container.setStyleSheet("""
            QWidget{
                background-color: rgba(35,35,35,220);
                border-radius:20px;
            }
        """)

        layout = QVBoxLayout(self.container)

        self.city = QLabel(CITY)
        self.city.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.temp = QLabel("--°C")
        self.temp.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.desc = QLabel("")

        self.desc.setAlignment(Qt.AlignmentFlag.AlignCenter)

        self.extra = QLabel("")
        self.extra.setAlignment(Qt.AlignmentFlag.AlignCenter)

        for lbl in [self.city, self.temp, self.desc, self.extra]:
            lbl.setStyleSheet("""
                color:white;
            """)

        self.city.setStyleSheet("""
            color:white;
            font-size:20px;
            font-weight:bold;
        """)

        self.temp.setStyleSheet("""
            color:white;
            font-size:40px;
            font-weight:bold;
        """)

        layout.addStretch()

        layout.addWidget(self.city)
        layout.addWidget(self.temp)
        layout.addWidget(self.desc)
        layout.addWidget(self.extra)

        layout.addStretch()

        self.update_weather()

        timer = QTimer(self)
        timer.timeout.connect(self.update_weather)
        timer.start(600000)

    def update_weather(self):
        try:
            weather = get_weather(CITY)

            self.temp.setText(f"{weather['temp']}°C")

            self.desc.setText(weather["description"])

            self.extra.setText(
                f"Ощущается {weather['feels']}°\n"
                f"Влажность {weather['humidity']}%"
            )

        except:
            self.temp.setText("Ошибка")
    def mousePressEvent(self, event):
        if event.button() == Qt.MouseButton.LeftButton:
            self.drag_position = event.globalPosition().toPoint() - self.frameGeometry().topLeft()
            event.accept()


    def mouseMoveEvent(self, event):
        if event.buttons() & Qt.MouseButton.LeftButton:
            self.move(event.globalPosition().toPoint() - self.drag_position)
            event.accept()


    def mouseReleaseEvent(self, event):
        self.drag_position = QPoint()



app = QApplication(sys.argv)

window = WeatherWidget()

window.show()

sys.exit(app.exec())