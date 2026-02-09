from PIL import ImageGrab
import os
import datetime

class ScreenshotManager:
    def __init__(self, output_dir="screenshots"):
        self.output_dir = output_dir
        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

    def take_screenshot(self):
        """Captures the screen and saves it with a timestamp."""
        try:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
            filename = f"screen_{timestamp}.png"
            filepath = os.path.join(self.output_dir, filename)
            
            screenshot = ImageGrab.grab()
            screenshot.save(filepath)
            return filepath
        except Exception as e:
            return None
